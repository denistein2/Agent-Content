# Agent Content — Golden Lion
Status: proposta para auditoria. Marca pessoal e canal editorial: @deniss.tech.

## Meta
R$ 7.500 em vendas até 31/12/2026. Proposta de controle: distinguir vendas contratadas, faturadas e recebidas; owner define qual conta para a meta. Nenhuma taxa histórica comprovada.

## Engenharia reversa
Hipótese: ticket R$ 1.500, 5 vendas, fechamento de 20% das reuniões, 40% dos contatos viram reuniões, 5 contatos por mil views. Arredondando para cima a cada etapa: 25 reuniões, 63 contatos, 12.600 views. Não é previsão. Fórmulas: vendas=ceil(meta/ticket); reuniões=ceil(vendas/taxa fechamento); contatos=ceil(reuniões/taxa qualificação); views=ceil(contatos*1000/contatos por mil). Combinar orgânico, indicações e prospecção humana. Metas acumuladas propostas: 07/12 R$1500; 14/12 R$3500; 21/12 R$5500; 31/12 R$7500.

## Ofertas candidatas (não aprovadas)
Sites, catálogos digitais, automações rápidas; ERP Food Control e Service Desk apenas conforme prontidão. Diagnóstico digital de 15 minutos como entrada. Validar preço, capacidade, escopo, margem e canal antes de ofertar.

## Funil
Atração (curiosidade/compartilhar) → conexão (seguir) → autoridade (salvar/demonstração) → captura (direct/diagnóstico) → venda (proposta). Nem todo seguidor é comprador. Segmentar desenvolvedores e empresários. Gatilhos: curiosidade, surpresa, identificação, oportunidade, prevenção, transformação. Sem clickbait ou promessa falsa.

## Skills propostas
- [Radar](skills/radar/SKILL.md)
- [Copywriter](skills/copywriter/SKILL.md)
- [Creative](skills/creative/SKILL.md)
- [Growth](skills/growth/SKILL.md)
- [Sales](skills/sales/SKILL.md)
- [Analytics](skills/analytics/SKILL.md)

Pipeline: Radar → Copywriter + Growth → Creative → revisão factual e humana → publicação manual → Sales + Analytics → feedback. Papéis podem ser executados por um único agente.

## Carrossel
6 slides 1080×1350: gancho, contexto, tensão, descoberta, utilidade, CTA. Exemplo hipotético: E se seu problema não fosse falta de clientes? / Imagine 100 interessados / O cliente pode desistir sem avisar / Investigue atendimento, catálogo e pedido / Revise a jornada antes de investir / Direct com VENDAS (após aprovação). Preto e amarelo como proposta visual; validar contraste e legibilidade. Canva para validar, HTML/CSS + Playwright para exportar PNG, Remotion para vídeo, Figma opcional. Mockup não é arte exportada.

## Custódia
content/YYYY/MM/DD/{radar,copywriting,carousel,distribution}.md. Registrar fonte, data, status, hipótese, CTA e revisão. Entrega por Gmail proposta, não configurada. Repositório público: somente documentação autorizada e conteúdo publicável; sem leads, credenciais, métricas privadas ou dados de clientes. Não publicar/agendar/enviar automaticamente. Golden Lion Lab somente leitura salvo ordem.

## Auditoria
Ver [despacho Claude](AUDIT_CLAUDE.md). Sem merge até decisão humana.
