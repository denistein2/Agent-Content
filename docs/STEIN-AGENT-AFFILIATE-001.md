# STEIN-AGENT-AFFILIATE-001
## Operação 50K — monetização de audiência por afiliados
Versão 1.0 | 2026-12-07 | Proposta para revisão | Agent Content

## 1. Prompt de missão
Atue como equipe multidisciplinar de engenharia de software, inteligência comercial, growth, conteúdo, analytics, compliance e QA. Sua missão é transformar o Agent Content em uma operação mensurável de monetização por afiliados, sem descaracterizar a marca editorial. Execute por gates, registre evidências, priorize validação comercial antes de construir infraestrutura e entregue resultados reproduzíveis. Não confunda documentação, simulação, código, publicação e receita realizada.

## 2. Benchmark e hipótese econômica
Um benchmark anônimo fornecido pelo solicitante declara, para novembro: R$ 33.500 de comissão, 69.929 cliques, 2.843 produtos pedidos, conversão de 4,02%, crescimento de 110,2% sobre outubro e 57% da comissão atribuída ao Mercado Livre. Os números são alegações não auditadas, não metas garantidas. Novembro inclui Black Friday. A razão 2.843/69.929 é 4,07%; a diferença de denominadores deve ser investigada. O EPC bruto implícito é R$ 0,479; o valor de R$ 0,48 rotulado CPC na referência pode ser outra métrica: não presumir custo pago. Os valores individuais de comissão aparentam somar R$ 34,9 mil; reconciliar antes de concluir. Não inferir lucro líquido, identidade ou canais privados.
Metas hipotéticas por mês: R$ 1.000, R$ 3.000, R$ 7.500, R$ 15.000, R$ 33.500 e R$ 50.000. Com EPC de R$ 0,479, R$ 50.000 exigiriam cerca de 104,4 mil cliques/mês; com EPC de R$ 0,10, 500 mil. Recalcular com dados próprios aprovados, não extrapolar sazonalidade.

## 3. G0 — descoberta e auditoria (P0)
- Ler README, instruções, skills, handoffs, documentação editorial, issues e PRs relevantes. Inspecionar o estado real de main; mapear dependências e conflitos com PRs abertas. Não assumir que uma PR aberta já foi integrada.
- Criar matriz de benchmark com URLs, data/hora, evidência pública, métrica, denominador e grau de confiança. Se o perfil original não estiver disponível, marcar UNKNOWN e continuar com benchmarks públicos anônimos ou comparáveis. Não inventar identidade, receita, tráfego ou dados de concorrentes.
- Investigar canais públicos, frequência, formatos, categorias, CTAs, funis, sazonalidade e sinais verificáveis de tráfego pago. Não acessar comunidades privadas sem autorização, coletar dados pessoais ou copiar criativos.
- Verificar documentação oficial atual de Mercado Livre, Amazon, Shopee, KaBuM! e AliExpress: elegibilidade, aprovação, canais admitidos, atribuição, janela, comissões, devoluções, APIs, políticas de preço/imagem, links, cupons, pagamento e restrições. Registrar URL e data; classificar VERIFIED / UNKNOWN / BLOCKED. Não assumir acesso a APIs nem taxas.
- Avaliar alternativas existentes com licença, manutenção, integração, custo, segurança e decisão REUSE / INTEGRATE / DEFER. Preferir recursos existentes a novos serviços.
Aceite G0: mapa do repositório, matriz de evidências, matriz de programas e decisão de um programa piloto elegível, ou bloqueio explícito com alternativa.

## 4. G1 — piloto comercial manual (P0)
- Começar com tecnologia, informática, acessórios e produtividade; testar demanda e aderência editorial, não só comissão.
- Selecionar 10 ofertas verificáveis e criar 10 peças originais distribuídas entre comparativos, utilidade, oportunidade e review fundamentado. Evitar falsa escassez, promessas exageradas, preços desatualizados ou alegações de uso pessoal não comprovado.
- Preparar calendário de sete dias: 1–2 peças comerciais/dia como hipótese inicial, misturadas à programação editorial normal. Aprovação humana antes de qualquer postagem. Sem publicação, compra, inscrição, mensagens em massa ou gasto automático.
- Usar link gerado pelo programa autorizado, identificação clara de publicidade/afiliação junto ao CTA, parâmetros permitidos e teste do destino. Se o canal não for aceito, usar alternativa aprovada ou bloquear. Não ocultar o destino nem interferir na atribuição.
- Registrar baseline, impressões, cliques elegíveis, pedidos, comissões estimadas/aprovadas, estornos e custos. Não guardar dados pessoais, credenciais ou leads neste repositório público.
Aceite G1: catálogo com 10 ofertas ou justificativa documentada, 10 rascunhos aprováveis, plano de medição e pelo menos um fluxo de link validado sem compra simulada real. Resultado comercial real só após aprovação, publicação e janela de atribuição.

## 5. G2 — arquitetura mínima e implementação condicionada (P1)
Fluxo: Radar → qualificação → catálogo → copy/criativos → revisão humana → distribuição autorizada → atribuição → reconciliação → decisão editorial.
Componentes lógicos, não obrigatoriamente novos serviços: Offer Radar; Offer Scoring; Content Studio; Affiliate Link Registry; Analytics; Compliance Gate. Reutilizar módulos existentes e respeitar a stack efetivamente encontrada. Só criar infraestrutura após decisão registrada e necessidade comprovada pelo piloto.
Modelo lógico proposto: merchant_program, offer_snapshot, campaign, creative, affiliate_link, publication, metric_snapshot, commission_event, experiment, approval_event. Identificadores opacos; moeda BRL/ISO 4217; valores monetários em centavos; timestamps UTC com apresentação BRT; snapshots imutáveis e origem registrada. Distinguir dado real, estimado, importado e mock.
Contrato de adaptador: discoverOffers (se permitido), validateOffer, generateOrRegisterLink, importMetrics, reconcileCommissions. Suportar importação CSV/manual quando API indisponível; validação de esquema, idempotência, deduplicação, limites e backoff. Não simular integração como operacional.
Score inicial normalizado 0–100: aderência editorial 30%, demanda evidenciada 25%, comissão potencial 20%, qualidade/credibilidade 15%, disponibilidade 10%. Bloquear oferta expirada, indisponível, não autorizada ou sem evidência; risco de compliance prevalece sobre score. Ajustar pesos após experimento.
UI proposta: fila de ofertas, revisão de criativos, registro de links, painel do funil e reconciliação. Dados mock explicitamente marcados. Controle de acesso, segregação por conta, segredos server-side, logs redigidos, retenção mínima e respeito à LGPD/políticas aplicáveis. Não alterar produção, migrations ou deploy sem autorização separada.
Aceite G2: ADR com alternativas, contrato testável, protótipo isolado, testes unitários e de contrato, documentação de riscos e rollback. Se G1 não justificar código, entregar NO-BUILD com evidência.

## 6. G3 — mensuração e escala (P1)
Definir KPIs com janela, fonte e denominador: CTR = cliques/impressões; CVR = pedidos atribuídos/cliques elegíveis; EPC bruto = comissão estimada/cliques; EPC aprovado = comissão aprovada/cliques; receita líquida operacional = comissão recebida menos estornos não incorporados, mídia, ferramentas, produção e demais custos; evitar dupla contagem. CPC pago = gasto de mídia/cliques pagos; ROAS de afiliado = comissão atribuída/gasto de mídia. Separar pedidos de itens e estimado de recebido; contabilizar impostos conforme regime aplicável.
Teste A/B com uma variável por vez (gancho, formato, CTA ou horário); documentar tamanho da amostra, hipótese, período, resultados e limitações. Não declarar vencedor com amostra insuficiente.
Proposta de gate de escala: observar dois ciclos completos de atribuição/reconciliação, margem de contribuição positiva e estabilidade suficiente antes de aumentar volume; qualquer mídia paga exige orçamento autorizado e limite de perda. Pausar se violação de política, oferta inválida, margem negativa persistente ou queda material de qualidade editorial.
Aceite G3: painel reconciliado, relatório por canal/produto/criativo, decisões STOP / ITERATE / SCALE fundamentadas em dados próprios. R$ 50 mil é objetivo aspiracional, não critério de aceite técnico.

## 7. Kanban e sequência
P0 | A01 auditoria repo e benchmark → A02 matriz de programas → A03 escolha de piloto → A04 ofertas e criativos → A05 aprovação e instrumentação.
P1 | A06 coleta e reconciliação → A07 ADR e decisão build/no-build → A08 protótipo isolado (condicional) → A09 testes e revisão independente → A10 relatório e decisão de escala.
P2 | A11 novos programas → A12 integrações autorizadas → A13 canais adicionais e produtos próprios (após validação).
Estados: BACKLOG, READY, IN_PROGRESS, BLOCKED, REVIEW, DONE. Cada item: responsável proposto, dependência, critério de aceite, evidência e próxima ação. Só marcar DONE com artefato verificável; não inventar progresso.

## 8. Entregáveis e Quality Gate
Entregar relatório G0, matriz de fontes/programas, catálogo piloto, calendário, criativos originais, registro de links, dicionário de KPIs, plano de experimentos, ADR (se aplicável), plano de testes, relatório de execução e handoff. Arquivos públicos contêm apenas documentação ou exemplos sintéticos; dados operacionais ficam em ambiente privado aprovado.
Criar branches de escopo pequeno e PRs revisáveis; commits descritivos; CI quando existente; reportar SHA, arquivos alterados, testes executados, falhas, itens não verificados, dependências e rollback. Não mesclar nem publicar automaticamente. Revisão independente para segurança/compliance antes de promover.
Definition of Done: fontes datadas e rastreáveis; nenhuma métrica inventada; aprovação humana preservada; testes pertinentes executados ou explicitamente NOT_RUN; nenhuma credencial, dado pessoal ou lead no Git; critérios de aceite demonstrados; handoff reproduzível.

## 9. Ordem de execução para o agente
Comece por G0 agora. Primeiro leia o repositório e produza o mapa de lacunas. Não comece por construir dashboard, comprar mídia ou automatizar postagens. Se houver bloqueio de acesso, entregue o que é verificável e declare o requisito faltante. Depois apresente a decisão de piloto com evidências e avance apenas nos gates autorizados. Ao encerrar, informe status PASS / PASS_WITH_FINDINGS / BLOCKED, fatos, hipóteses, custos, riscos e próximo passo único. Mantenha comunicação em português brasileiro.
