# Triagem de material bruto via IA (substitui a função de logger)

Vale para: editores de vídeo, supervisão de edição e atendimento/CS.

**Status: POP emitido (VAN-POP-MKT-001, versão 1.0, 27/07/2026). Sem evidência de execução nas fontes consultadas** (o bloco de assinaturas está em branco na cópia lida e não há registros de transcrição ou auditoria por amostragem). Confirmar com a Diana se o processo está em uso.

**Documento oficial:** o POP está no SGQ Vanguarda (classificação "Confidencial"; por isso o arquivo não foi copiado para esta pasta). Este é um resumo operacional.

## Quando usar
Material bruto **com 15 minutos ou mais, sem roteiro de corte definido** (depoimentos, institucionais, entrevistas, "diamantes", materiais de campanha).

**Fora do escopo:** material com roteiro ou decupagem já definidos pelo atendimento; peças curtas de social (< 15 min de bruto); geração de imagem ou vídeo sintético por IA com pessoas reais (vedado); estratégia de campanha e direção de arte.

## Passo a passo
1. **Atendimento/CS** grava o bruto e preenche o **mini-briefing** no Iclips, com 3 campos: objetivo, temas esperados, indicação de áudio separado.
2. O job é distribuído ao editor.
3. **Gateway:** se o mini-briefing não estiver preenchido, a supervisão bloqueia o job e devolve ao atendimento, com print e registro no grupo.
4. **Editor transcreve** o bruto com timestamp (Premiere Pro ou ferramenta de transcrição). Meta: 15 minutos.
5. **Consolida** transcrição + briefing em um único pacote de contexto. Meta: 15 minutos.
6. **Executa o prompt padrão** na IA (GPT, Gemini ou DeepSeek), pedindo blocos por tema, pontos fortes e ordem de montagem sugerida.
7. **Valida e decide o corte.** A IA sugere, o editor decide. Corte final até D+1, conforme o prazo do job.
8. **Auditoria mensal** pela supervisão, por amostragem de, no mínimo, 10% dos jobs elegíveis.

## Indicadores
| Indicador | Meta |
|---|---|
| Tempo de triagem (do bruto ao corte validado) ÷ duração do bruto | ≤ 30% |
| Jobs bloqueados por briefing incompleto | < 15% (semanal) |
| Retrabalho por falha de comunicação (por exemplo, áudio separado não sinalizado) | < 5% (mensal) |
| Adoção: jobs elegíveis processados via IA | ≥ 80% (mensal) |

## Registros
Transcrição e saída da IA na pasta do job no Drive (retenção de 2 anos). Print e log de job bloqueado no grupo e no Drive (2 anos). Relatório de auditoria mensal no Drive (3 anos).

## Riscos principais
Bruto sem mini-briefing gera triagem sem direção; áudio separado não sinalizado causa retrabalho; IA pode descaracterizar depoimento sensível, por isso a validação humana é obrigatória; materiais maiores que 1 hora exigem pré-briefing antes da gravação.

## Oportunidades já mapeadas no POP
Automatizar a transcrição pela integração Iclips + ferramenta de transcrição; criar biblioteca de prompts padrão por tipo de material; incluir a métrica de tempo de triagem no dashboard.
