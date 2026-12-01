---
name: whatsapp-vendas
description: Planejar mensagens de WhatsApp e DM conforme sinais de intenção comercial, com recuperação de checkout, suporte ao pagamento e nutrição consentida.
version: 0.1.0
status: candidate
---
# WhatsApp Vendas — extensão operacional de Sales

## Escopo
Produzir exclusivamente rascunhos e um plano de contato para revisão humana. Não enviar, configurar integrações, cobrar, alterar checkout ou acessar dados reais. Funciona de forma independente enquanto Sales (PR #1) e ERR (PR #2) aguardam revisão; após integração, recebe oferta e segmentos aprovados de Sales/ERR e devolve métricas agregadas a Analytics.

## Entradas
Oferta real, preço e condições aprovados; público e linguagem observada; objetivo (checkout, atendimento ou reunião); presença de evento; sinais disponíveis e sua confiabilidade; ferramenta/canal; origem do contato, autorização para contato, preferências e horário permitido. Perguntar apenas dados ausentes relevantes. Trabalhar com placeholders e dados sintéticos no Git público.

## Gates
- G0: oferta, público e preço identificados; caso contrário STOP para prescrição específica.
- G1: mapear sinais efetivamente detectáveis; sem evidência do estado, não gerar mensagem acionável para ele.
- G2: conferir autorização aplicável, canal, opt-out, horário, frequência e políticas vigentes antes de qualquer proposta de ativação. Sem autorização verificável, somente exemplo sintético, nunca fila de envio.
- G3: validar disponibilidade, links e condições da oferta; não inventar provas, números, escassez, descontos ou resultados. Descontos exigem justificativa, aprovação e regras do setor.
- G4: revisão humana explícita de cada texto e da sequência. Aprovação editorial não autoriza integração ou disparo. A execução permanece fora de escopo.

## Procedimento
1. Ler [KB operacional](KB-whatsapp-vendas.md), distinguindo referência metodológica de hipótese e evidência própria.
2. Mapear estados observáveis e objetivo de cada segmento: confirmar inscrição, lembrar evento, recuperar checkout, apoiar pagamento pendente ou falho, nutrir contato.
3. Selecionar apenas os estados sustentados pelas entradas. A ordem de intenção é qualitativa, não uma pontuação preditiva. Não presumir causa do abandono.
4. Definir gatilho, atraso candidato, condição de elegibilidade, objetivo, tom e saída/condição de parada. Uma mensagem, uma ação; não pressionar; usar linguagem natural, sem travessão ou fórmula “não é sobre X, é sobre Y” na copy final.
5. Redigir mensagens individualmente, em blocos copiáveis, com variáveis explícitas; oferecer canal de resposta humano especialmente em falha ou pendência de pagamento. Se houver assistente automatizado, não se passar por humano.
6. Aplicar revisão de segurança, deduplicação, validade do estado e supressão. Compra confirmada cancela recuperação; opt-out bloqueia marketing; não confundir recuperação com atendimento transacional necessário.
7. Entregar plano e experimento; registrar handoff sem dados pessoais.

## Saída
Mapa de estados, eventos e evidências; tabela de objetivo/tom/timing/condições de parada; rascunhos isolados; cadência de evento se aplicável; hipóteses de teste, métricas e pendências; decisão humana necessária. Rotular SEM PROVA quando faltarem evidências; não transformar hipóteses em promessas. Status padrão: RASCUNHO / NÃO EXECUTADO.

## Variações por negócio
Varejo local: atendimento, catálogo e retorno consentido. Serviço/B2B consultivo: priorizar diagnóstico/reunião quando esse for o objetivo aprovado. Afiliado: limitar-se a sinais sob controle próprio; não presumir acesso a eventos do checkout do produtor. Em setores regulados, não presumir permissões para ofertas, alegações ou descontos; verificar normas aplicáveis antes de aprovar.

## Aceite
Ver [testes de aceitação e métricas](tests/acceptance.md). Revisão independente e aprovação de direitos/uso antes de merge. Nenhuma automação, publicação ou dados de leads no Git público.
