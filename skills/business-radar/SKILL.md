---
name: business-radar
description: Qualificar oportunidades B2B a partir de fontes empresariais públicas, conectando radar, copywriting, growth e vendas com revisão humana.
version: 0.1.0
mission: STEIN-BI-001
---

# Stein Business Radar

## Objetivo
Transformar descoberta de empresas em hipóteses comerciais verificáveis, sem confundir presença digital, alcance ou cadastro empresarial com necessidade de compra.

## Entradas
Segmento, região, janela de abertura, fontes públicas autorizadas, oferta disponível e critérios de qualificação. Consultar dados abertos oficiais da Receita Federal e canais institucionais; verificar atualidade e termos de uso. Não coletar contatos pessoais, cruzar identidades por nome/endereço ou fazer scraping indiscriminado.

## Fluxo
1. Discovery: localizar empresas compatíveis com o ICP; confirmar razão social, situação, data e CNAE quando relevantes. Não inferir produto pelo CNAE.
2. Research: verificar site oficial, oferta, público, CTA, demonstração, redes e sinais públicos de atividade. Separar observação de inferência; registrar fonte e data.
3. Intelligence: formular hipótese de dor e serviço compatível. Classificar evidência, aderência à oferta e lacunas. Dados ausentes ficam como não verificados, nunca zero.
4. Copywriter: criar até três exemplos de gancho, conteúdo e CTA adequados ao segmento, sem alegações não comprovadas.
5. Growth: propor teste pequeno, métrica, janela de observação e custo estimado. Não tratar visualizações como pessoas únicas, leads ou vendas.
6. Sales: preparar abordagem individual pelo canal empresarial autorizado, perguntar sobre necessidade e pedir permissão antes de encaminhar material. Não disparar mensagens nem prometer resultados.
7. Orquestrador: revisar fatos, hipóteses, privacidade, capacidade de entrega e autorização humana. Encaminhar registro de lead exclusivamente ao CRM privado.

## Saída
Relatório com evidências (fonte, data, observação), hipóteses, oportunidade, amostra editorial, teste, próxima ação e responsável. Status: descoberto → pesquisado → hipótese formulada → contato autorizado → contato realizado → necessidade validada → proposta → ganho/perdido. Não avançar status sem evidência; contato não implica resposta ou venda.

## Gates obrigatórios
- G1: fonte institucional e identidade empresarial verificadas; endereço compartilhado não comprova vínculo.
- G2: necessidade, orçamento e autoridade de compra ficam desconhecidos até confirmação.
- G3: dados pessoais, leads, mensagens, prints e histórico comercial ficam fora deste Git público. Exemplos aqui devem ser fictícios, não reidentificáveis.
- G4: revisão humana antes de qualquer contato, publicação, cobrança ou proposta; respeitar LGPD, termos dos canais, oposição e opt-out. Sem spam ou automação de prospecção nesta versão.
- G5: registrar resultados reais no ambiente privado e não alegar sucesso sem evidência.

## Integração proposta
Radar → business-radar → copywriter → growth → sales / whatsapp-vendas → orquestrador → analytics. As skills citadas em PRs paralelas são dependências propostas, não capacidades já incorporadas; operação manual enquanto não estiverem disponíveis.
