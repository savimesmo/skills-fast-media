import { resolveImageAspectRatio, resolveImageModel, ImageModel, ModelDisplayName } from './constants.js';
import { AuthError, GenerationError } from './exceptions.js';
import { get_auth_token, type AuthResult } from './utils/get-auth-token.js';
import { type CookieMap } from './utils/cookie-file.js';
import { sleep } from './utils/http.js';
import { logger } from './utils/logger.js';
import {
  CdpConnection,
  get_cdp_port,
  wait_for_chrome_debug_port,
  ensure_chrome_cdp,
} from './utils/load-browser-cookies.js';

export type FlowClientOptions = {
  verbose?: boolean;
};

export type GenerateImagesOptions = {
  prompt: string;
  model?: string;
  aspect?: string;
  count?: number;
  projectId?: string;
};

export type GenerationResult = {
  projectId: string;
};

export class FlowClient {
  public accessToken: string | null = null;
  public cookies: CookieMap = {};
  public verbose: boolean;

  private cdp: CdpConnection | null = null;
  private cdpPage: CdpConnection | null = null;
  private cdpSessionId: string | null = null;
  private cdpTargetId: string | null = null;
  private cdpPort: number = 0;
  private _initialized = false;

  constructor(opts: FlowClientOptions = {}) {
    this.verbose = opts.verbose ?? false;
  }

  /** Initialize: get OAuth token + connect CDP */
  async init(): Promise<void> {
    if (this._initialized) return;

    // Get auth token
    let auth: AuthResult;
    try {
      auth = await get_auth_token(this.verbose);
    } catch (e) {
      throw new AuthError(`Failed to authenticate: ${e instanceof Error ? e.message : String(e)}`);
    }

    this.accessToken = auth.accessToken;
    this.cookies = auth.cookies;

    // Connect to Chrome CDP for UI automation
    await this.ensureCdp();

    this._initialized = true;
    logger.success('Flow client initialized (UI automation mode).');
  }

  private async ensureCdp(): Promise<void> {
    if (this.cdp && this.cdpSessionId) return;

    const port = get_cdp_port();
    this.cdpPort = port;
    await ensure_chrome_cdp(this.verbose);
    const wsUrl = await wait_for_chrome_debug_port(port, 30_000);
    this.cdp = await CdpConnection.connect(wsUrl, 15_000);

    // Find or create a Flow tab
    const targets = await this.cdp.send<{ targetInfos: Array<{ targetId: string; url: string; type: string }> }>('Target.getTargets');
    let flowTab = targets.targetInfos.find(t => t.type === 'page' && t.url.includes('labs.google/fx'));

    let targetId: string;
    if (flowTab) {
      targetId = flowTab.targetId;
      if (this.verbose) logger.debug(`Reusing existing Flow tab: ${flowTab.url}`);
    } else {
      const res = await this.cdp.send<{ targetId: string }>('Target.createTarget', {
        url: 'https://labs.google/fx/zh/tools/flow',
        newWindow: false,
      });
      targetId = res.targetId;
      await sleep(8000); // Wait for page to load
    }

    // Open page WS BEFORE attaching flat session.
    // When the page WS is established first, Chromium routes Input.dispatchMouseEvent
    // from that connection through the real browser input pipeline (isTrusted=true).
    // If flat session is attached first and page WS opened second, Input events from
    // the page WS no longer reach the live React/Radix tree.
    const pageWsUrl = `ws://127.0.0.1:${port}/devtools/page/${targetId}`;
    this.cdpPage = await CdpConnection.connect(pageWsUrl, 15_000);
    if (this.verbose) logger.debug(`Page WS connected: ${pageWsUrl}`);

    const { sessionId } = await this.cdp.send<{ sessionId: string }>('Target.attachToTarget', { targetId, flatten: true });
    this.cdpSessionId = sessionId;
    this.cdpTargetId = targetId;
    await this.cdp.send('Runtime.enable', {}, { sessionId });
  }

  private async getCurrentUrl(): Promise<string> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    return (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
      expression: 'location.href',
      returnByValue: true,
    }, { sessionId: this.cdpSessionId }))?.result?.value || '';
  }

  private async waitForProjectUrl(timeoutMs: number): Promise<string | null> {
    const start = Date.now();

    while (Date.now() - start < timeoutMs) {
      const url = await this.getCurrentUrl();
      const projectId = url.match(/project\/([a-f0-9-]+)/)?.[1];
      if (projectId) return projectId;
      await sleep(500);
    }

    return null;
  }

  private async waitForListingCreateButton(timeoutMs: number): Promise<void> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    const start = Date.now();
    while (Date.now() - start < timeoutMs) {
      const status = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
        expression: `(() => {
          const urlOk = location.href.includes('/tools/flow');
          const ready = document.readyState === 'complete' || document.readyState === 'interactive';
          const hasCreate = Array.from(document.querySelectorAll('a, button')).some((el) => {
            const text = (el.textContent || '').replace(/\\s+/g, ' ').trim();
            return text.includes('新建项目') || text.includes('New project') || text.includes('Create project');
          });
          return urlOk && ready && hasCreate ? 'ready' : 'waiting';
        })()`,
        returnByValue: true,
      }, { sessionId: this.cdpSessionId }))?.result?.value;

      if (status === 'ready') return;
      await sleep(500);
    }

    throw new GenerationError('Flow listing did not become ready for UI project creation.');
  }

  private async clickCreateProjectButton(): Promise<boolean> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    const result = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
      expression: `(() => {
        const normalize = (value) => (value || '').replace(/\\s+/g, ' ').trim();
        const isVisible = (el) => !!el && !!(el.offsetWidth || el.offsetHeight || el.getClientRects().length);

        const candidates = Array.from(document.querySelectorAll('a, button'));
        for (const el of candidates) {
          const text = normalize(el.textContent);
          if (!isVisible(el)) continue;
          if (text.includes('新建项目') || text.includes('New project') || text.includes('Create project')) {
            el.click();
            return 'clicked';
          }
        }

        return 'not-found';
      })()`,
      returnByValue: true,
    }, { sessionId: this.cdpSessionId }))?.result?.value;

    return result === 'clicked';
  }

  /**
   * Navigate to a project page in the browser and wait for it to load.
   */
  private async navigateToProject(projectId: string): Promise<boolean> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    const url = `https://labs.google/fx/zh/tools/flow/project/${projectId}`;
    if (this.verbose) logger.debug(`Navigating to project: ${projectId}`);

    const currentUrl = await this.getCurrentUrl();
    if (currentUrl.includes(`/project/${projectId}`)) {
      if (this.verbose) logger.debug('Already on project page');
      return false; // no navigation performed
    }

    await this.cdp.send('Page.navigate', { url }, { sessionId: this.cdpSessionId });

    const resolvedProjectId = await this.waitForProjectUrl(20_000);
    if (resolvedProjectId !== projectId) {
      const finalUrl = await this.getCurrentUrl();
      throw new GenerationError(`Failed to navigate to project page. URL: ${finalUrl}`);
    }
    return true; // navigation happened
  }

  /**
   * Navigate to Flow listing and create a project through the UI.
   */
  private async createProjectViaUI(): Promise<string> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    for (let attempt = 1; attempt <= 2; attempt++) {
      await this.cdp.send('Page.navigate', {
        url: 'https://labs.google/fx/zh/tools/flow',
      }, { sessionId: this.cdpSessionId });

      await this.waitForListingCreateButton(20_000);

      const clicked = await this.clickCreateProjectButton();
      if (!clicked) {
        throw new GenerationError('Could not find the UI "新建项目" button on the Flow listing page.');
      }

      const projectId = await this.waitForProjectUrl(20_000);
      if (projectId) {
        if (this.verbose) logger.debug(`Created project via UI: ${projectId}`);
        return projectId;
      }

      if (this.verbose) logger.debug(`UI project creation attempt ${attempt} did not reach a project page, retrying...`);
    }

    const finalUrl = await this.getCurrentUrl();
    throw new GenerationError(`Failed to create project via UI. URL: ${finalUrl}`);
  }

  /**
   * Wait until the project page has fully rendered (Nano Banana button + Slate editor visible).
   * Must be called after navigateToProject to avoid race conditions.
   */
  private async waitForProjectPageReady(timeoutMs = 20_000): Promise<void> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    const start = Date.now();
    while (Date.now() - start < timeoutMs) {
      const ready = (await this.cdp.send<{ result: { value?: boolean } }>('Runtime.evaluate', {
        expression: `(() => {
          const hasEditor = !!document.querySelector('[data-slate-editor]');
          const hasBanana = Array.from(document.querySelectorAll('button'))
            .some(b => b.textContent?.includes('Nano Banana'));
          return hasEditor && hasBanana;
        })()`,
        returnByValue: true,
      }, { sessionId: this.cdpSessionId }))?.result?.value;

      if (ready) return;
      await sleep(500);
    }

    if (this.verbose) logger.debug('waitForProjectPageReady timed out — continuing anyway');
  }

  /**
   * Send a real CDP mouse click at a DOM element's center using a fresh page-level connection.
   * Matches elements whose trimmed textContent === label OR ends with label (icon+label buttons).
   * Picks the SHORTEST match to avoid selecting a parent container over its specific child button.
   */
  private async cdpClickElement(label: string): Promise<string> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    const coords = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
      expression: `(() => {
        const label = ${JSON.stringify(label)};
        const sel = 'button,[role="option"],[role="menuitem"],[role="radio"],label,div[tabindex],span[tabindex]';
        let best = null;
        for (const el of document.querySelectorAll(sel)) {
          const t = (el.textContent||'').replace(/\\s+/g,' ').trim();
          const r = el.getBoundingClientRect();
          if (r.width < 5 || r.height < 5) continue;
          if (t === label || t.endsWith(label) || t.endsWith(' ' + label)) {
            if (!best || t.length < best.t.length) best = { x: r.x + r.width/2, y: r.y + r.height/2, text: t, t };
          }
        }
        return best ? JSON.stringify({ x: best.x, y: best.y, text: best.text }) : null;
      })()`,
      returnByValue: true,
    }, { sessionId: this.cdpSessionId }))?.result?.value;

    if (!coords) return 'not-found';

    const { x, y, text } = JSON.parse(coords);
    if (!this.cdpPage) throw new Error('Page WS not connected');
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mouseMoved',   x, y });
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 });
    await sleep(80);
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 });
    return `clicked:${text}`;
  }

  /**
   * Configure the UI: open the settings popover (Nano Banana button), then select
   * aspect ratio (e.g. 9:16) and image count. Uses real CDP mouse events because
   * Radix UI triggers ignore synthetic dispatchEvent clicks.
   *
   * Uses the persistent this.cdpPage connection (opened before the flat session was
   * attached in ensureCdp). Order matters: page WS established first → Chromium routes
   * Input events through the live browser input pipeline. Page WS opened after a flat
   * session exists → Input events do not reach the Radix component tree.
   */
  private async configureUI(model: string, aspect: string, count: number): Promise<void> {
    if (!this.cdp || !this.cdpSessionId || !this.cdpPage) throw new Error('CDP not connected');

    const modelDisplay = ModelDisplayName[model] || model;
    const isPortrait = aspect.includes('PORTRAIT');
    const countLabel = `x${count}`;

    if (this.verbose) logger.debug(`Configuring UI: model=${modelDisplay}, aspect=${isPortrait ? '9:16' : '16:9'}, count=${countLabel}`);

    // Step 1: Get CSS coordinates of the "Nano Banana" button via flat session.
    const btnCoords = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
      expression: `(() => {
        for (const btn of document.querySelectorAll('button')) {
          if (btn.textContent?.includes('Nano Banana')) {
            btn.scrollIntoView({ behavior: 'instant', block: 'center' });
            const r = btn.getBoundingClientRect();
            return JSON.stringify({ x: r.x + r.width/2, y: r.y + r.height/2 });
          }
        }
        return null;
      })()`,
      returnByValue: true,
    }, { sessionId: this.cdpSessionId }))?.result?.value;

    if (!btnCoords) {
      if (this.verbose) logger.debug('Nano Banana button not found — skipping UI configuration');
      return;
    }

    const { x: bx, y: by } = JSON.parse(btnCoords);

    // Click the button using the persistent page WS (opened before the flat session).
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mouseMoved',   x: bx, y: by });
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mousePressed', x: bx, y: by, button: 'left', clickCount: 1 });
    await sleep(80);
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x: bx, y: by, button: 'left', clickCount: 1 });

    if (this.verbose) logger.debug(`Opened settings popover at (${Math.round(bx)}, ${Math.round(by)})`);

    // Step 2: Wait for popover to open (data-state="open") and portal children to render.
    const start = Date.now();
    while (Date.now() - start < 5000) {
      const state = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
        expression: `(() => { for (const b of document.querySelectorAll('button')) { if (b.textContent?.includes('Nano Banana')) return b.getAttribute('data-state'); } return null; })()`,
        returnByValue: true,
      }, { sessionId: this.cdpSessionId }))?.result?.value;
      if (this.verbose) logger.debug(`Popover state: ${state}`);
      if (state === 'open') break;
      await sleep(200);
    }
    await sleep(800); // Wait for portal children (aspect ratio buttons) to fully render

    if (this.verbose) {
      const dump = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
        expression: `(() => {
          const els = [];
          for (const el of document.querySelectorAll('button,[role="option"],[role="menuitem"],[role="radio"],label')) {
            const t = (el.textContent||'').replace(/\\s+/g,' ').trim();
            const r = el.getBoundingClientRect();
            if (r.width > 5 && r.height > 5 && t) els.push('"' + t.slice(0,50) + '"');
          }
          return els.join(', ');
        })()`,
        returnByValue: true,
      }, { sessionId: this.cdpSessionId }))?.result?.value;
      logger.debug(`Visible buttons when popover should be open: ${dump}`);
    }

    // Step 3: Click count FIRST (x1/x2/x3/x4) — count click keeps the popover open.
    // Aspect ratio click closes the popover (Radix RadioGroup single-select behavior).
    const countResult = await this.cdpClickElement(countLabel);
    if (this.verbose) logger.debug(`Count: ${countResult}`);
    await sleep(300);

    // Step 4: Click aspect ratio LAST — closes the popover.
    const aspectLabel = isPortrait ? '9:16' : '16:9';
    const aspectResult = await this.cdpClickElement(aspectLabel);
    if (this.verbose) logger.debug(`Aspect ratio: ${aspectResult}`);
    await sleep(500); // Wait for popover close animation

    if (this.verbose) logger.debug('UI configuration complete');
  }

  /**
   * Input prompt into the Slate editor via CDP.
   */
  private async inputPrompt(prompt: string): Promise<void> {
    if (!this.cdp || !this.cdpSessionId) throw new Error('CDP not connected');

    // Focus the Slate editor
    await this.cdp.send('Runtime.evaluate', {
      expression: `document.querySelector('[data-slate-editor]')?.focus()`,
      returnByValue: true,
    }, { sessionId: this.cdpSessionId });
    await sleep(300);

    // Select all existing text
    await this.cdp.send('Input.dispatchKeyEvent', {
      type: 'keyDown', key: 'a', code: 'KeyA', modifiers: 2,
      windowsVirtualKeyCode: 65, nativeVirtualKeyCode: 65,
    }, { sessionId: this.cdpSessionId });
    await this.cdp.send('Input.dispatchKeyEvent', {
      type: 'keyUp', key: 'a', code: 'KeyA', modifiers: 2,
      windowsVirtualKeyCode: 65, nativeVirtualKeyCode: 65,
    }, { sessionId: this.cdpSessionId });
    await sleep(200);

    // Insert the prompt text
    await this.cdp.send('Input.insertText', { text: prompt }, { sessionId: this.cdpSessionId });
    await sleep(500);

    // Verify
    const editorText = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
      expression: `document.querySelector('[data-slate-editor]')?.textContent || ''`,
      returnByValue: true,
    }, { sessionId: this.cdpSessionId }))?.result?.value || '';

    if (!editorText.includes(prompt.slice(0, 20))) {
      throw new GenerationError('Failed to input prompt into editor');
    }

    if (this.verbose) logger.debug(`Prompt entered: "${prompt.slice(0, 50)}..."`);
  }

  /**
   * Click the Create/Generate button using a real CDP mouse event.
   * Flow's create button requires a trusted click (isTrusted=true), just like the
   * Radix popover trigger — synthetic btn.click() is ignored.
   */
  private async clickCreate(): Promise<void> {
    if (!this.cdp || !this.cdpSessionId || !this.cdpPage) throw new Error('CDP not connected');

    const coords = (await this.cdp.send<{ result: { value?: string } }>('Runtime.evaluate', {
      expression: `(() => {
        for (const btn of document.querySelectorAll('button')) {
          const t = (btn.textContent||'').replace(/\\s+/g,' ').trim();
          if ((t.includes('arrow_forward') && t.includes('创建')) || t.includes('Create') || t.includes('Generate')) {
            const r = btn.getBoundingClientRect();
            if (r.width > 5 && r.height > 5) return JSON.stringify({ x: r.x + r.width/2, y: r.y + r.height/2 });
          }
        }
        return null;
      })()`,
      returnByValue: true,
    }, { sessionId: this.cdpSessionId }))?.result?.value;

    if (!coords) throw new GenerationError('Create button not found on page');

    const { x, y } = JSON.parse(coords);
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mouseMoved',   x, y });
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 });
    await sleep(80);
    await this.cdpPage.send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 });

    if (this.verbose) logger.debug('Create button clicked');
  }

  /**
   * Generate images via UI automation.
   * Creates or reuses a Flow project through the UI, configures options, inputs the prompt, and clicks Create.
   */
  /**
   * Restore trusted Input routing after any Page.navigate.
   *
   * Page.navigate via flat session disrupts Input.dispatchMouseEvent routing through
   * the existing page WS. Fix: close the page WS and reopen it BEFORE reattaching
   * the flat session — this restores the "page WS predates flat session" invariant
   * that Chromium requires for trusted input routing.
   *
   * After close+reopen, Chromium needs ~15-20 s before Input events reliably reach
   * the Radix tree (warm-up period). Prompt 1 after project creation may still fail
   * to open the popover during this window; since the settings button already shows
   * the correct 9:16×2 defaults, images will still be generated with correct settings.
   */
  private async refreshCdpAfterNavigation(): Promise<void> {
    if (!this.cdp || !this.cdpTargetId || !this.cdpPort) return;

    if (this.cdpSessionId) {
      try { await this.cdp.send('Target.detachFromTarget', { sessionId: this.cdpSessionId }); } catch {}
      this.cdpSessionId = null;
    }

    if (this.cdpPage) {
      this.cdpPage.close();
      this.cdpPage = null;
    }

    await sleep(800);

    const pageWsUrl = `ws://127.0.0.1:${this.cdpPort}/devtools/page/${this.cdpTargetId}`;
    this.cdpPage = await CdpConnection.connect(pageWsUrl, 15_000);

    const { sessionId } = await this.cdp.send<{ sessionId: string }>('Target.attachToTarget', {
      targetId: this.cdpTargetId, flatten: true,
    });
    this.cdpSessionId = sessionId;
    await this.cdp.send('Runtime.enable', {}, { sessionId });

    if (this.verbose) logger.debug('CDP refreshed after navigation (page WS close+reopen)');
  }

  async generateImages(opts: GenerateImagesOptions): Promise<GenerationResult> {
    await this.ensureInit();

    const model = resolveImageModel(opts.model ?? ImageModel.NARWHAL);
    const aspect = resolveImageAspectRatio(opts.aspect ?? '16:9');
    const count = opts.count ?? 2;

    // Create project via UI (ensures proper page state)
    const didCreateProject = !opts.projectId;
    const projectId = opts.projectId ?? await this.createProjectViaUI();

    // Navigate to project if needed
    const didNavigate = await this.navigateToProject(projectId);

    // Refresh CDP connections after any Page.navigate. Page.navigate via flat session leaves
    // the persistent page WS in a degraded state for Input events. Re-establishing page WS
    // first (then flat session) + allowing time for internal session routing restores trusted
    // input routing. Only needed when a navigation actually happened.
    if (didCreateProject || didNavigate) {
      await this.refreshCdpAfterNavigation();
    }

    // Wait for React components to finish rendering before interacting
    await this.waitForProjectPageReady();

    // Configure direction, count, and model in the UI
    await this.configureUI(model, aspect, count);

    // Input prompt
    await this.inputPrompt(opts.prompt);

    // Click create button (completion is detected by LLM via screenshots)
    logger.info(`Generating image: "${opts.prompt.slice(0, 60)}..."`);
    await this.clickCreate();

    logger.success('Generation complete.');

    return { projectId };
  }

  private async ensureInit(): Promise<void> {
    if (!this._initialized) await this.init();
    if (!this.accessToken) throw new AuthError('Not authenticated');
  }

  /** Clean up CDP connection */
  async close(): Promise<void> {
    this._initialized = false;
    this.accessToken = null;

    if (this.cdpPage) {
      this.cdpPage.close();
      this.cdpPage = null;
    }
    if (this.cdp) {
      this.cdp.close();
      this.cdp = null;
    }
    this.cdpSessionId = null;
  }
}
