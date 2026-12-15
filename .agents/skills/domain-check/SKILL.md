---
name: domain-check
description: "Verificação de domínio e site para a Stein Technology: disponibilidade e custo real com renovação de domínio para marca/projeto, estado do site de lead ou da própria Stein (fora do ar, só rede social, domínio próprio) e hipótese de e-mail compras@<domínio> sem afirmar que existe. Usa quando o Denis perguntar se um domínio está livre, quanto custa manter, ou pedir para checar o site/domínio de um lead. Nunca compra domínio nem envia e-mail sem confirmação explícita do Denis."
argument-hint: "[domínio ou nome da marca] [contexto: marca-stein|lead|cliente]"
license: MIT
metadata:
  author: Stein Technology
  version: "1.0.0"
  created: "2026-12-12"
  origin: "Adaptada da skill domain-check do repo denistein2/Agent-Content (PR #8, skills/domain-check/SKILL.md, 31 linhas) e do handoff AC-HANDOFF-DOMINIO-001 (2026-12-05), lidos via conector GitHub em 2026-12-12. Método original preservado; contextos de uso Stein acrescentados."
---

# Domain Check — Stein Technology

Verifica domínio e site em três situações: escolher domínio para marca ou
projeto da Stein, checar o domínio/site de um lead (dor de abordagem) e
conferir os domínios da própria Stein. Origem: skill `domain-check` do
repositório `denistein2/Agent-Content`, PR #8, nascida da verificação do
domínio "revolucionar" em 2026-12-05 (handoff AC-HANDOFF-DOMINIO-001).
O método abaixo preserva o original e soma o uso comercial da Stein.

## O limite da autonomia (não negociável)

- **Nunca comprar domínio sem confirmação explícita do Denis.** Comprar gasta
  dinheiro e não tem reembolso. Só com um "sim, compra X" claro, e
  reconsultando a disponibilidade logo antes da compra.
- **Consultar não reserva.** Disponibilidade muda a qualquer momento;
  registrar data e hora da consulta em toda entrega.
- **E-mail chutado é hipótese, não fato.** `compras@<domínio>` é a chave de
  abordagem do Denis para chegar ao dono/braço direito, mas pode não existir,
  voltar (bounce) ou ficar sem leitura. Nunca afirmar que o endereço existe
  ou que alguém leu. MX não é verificável nesta VM (DNS recusa até
  gmail.com): o único teste real é enviar com aprovação e observar bounce.
- Nada é enviado para lead/cliente sem aprovação do Denis — esta skill
  verifica e prepara; envio é outro passo (ver `email-marketing`).
- Se o nome se inspira em obra de terceiros (anime, filme, marca), alertar:
  inspiração no tom e na narrativa é ok; nome de personagem, logo, símbolo
  ou termo protegido na identidade, não.

## Fontes de verdade e ferramentas

- **Conector Vercel** (`/opt/hatch/connectors/vercel/CONNECTOR.md` — ler antes
  de usar; verificar conexão): disponibilidade e preço de domínios
  internacionais, com cotação antes de qualquer compra. É o caminho do
  método original (na sessão de origem, ferramentas de disponibilidade e
  preço em lote, até 50 domínios por chamada).
- **Conector DNS Doctor** (`/opt/hatch/connectors/dns_doctor/CONNECTOR.md`):
  registro, DNS, SPF/DKIM/DMARC e se o nome está livre — útil para checar
  domínio existente e saúde de e-mail do domínio.
- **`.br` não registra pela Vercel.** Para `.com.br` e demais `.br`, orientar
  checagem em registro.br ou usar consulta RDAP/WHOIS de `.br` se houver
  ferramenta; sem ferramenta, marcar ⚪ não verificado — nunca chutar status.
- Diagnóstico do lead: análise de Oportunidades do Space Agent Content
  (site, Instagram, Facebook, Maps — só o observado). Esta skill aprofunda o
  item domínio/site; não substitui o diagnóstico.
- Domínios Stein conhecidos: `steintechnology.com.br` (ativado) e
  `agentcontent.steintechnology.com.br` (a subir). Conferir estado real
  antes de afirmar que qualquer um está no ar.

## Parte A — Escolher domínio para marca/projeto

Método original da PR #8, preservado:

1. **Validar o TLD pedido.** Se a extensão não existir (ex.: `.ia`), dizer
   isso e mapear para a pretendida (`.ia` → `.ai`, ccTLD de Anguilla usado
   pelo mercado de IA). Não responder só "indisponível".
2. **Montar o lote de candidatas** (até 50 por chamada): o TLD pretendido;
   `.com`; TLDs de tech (`.io`, `.app`, `.dev`, `.ai`); variações próximas
   do nome (plural, adjetivo, hífen); para mercado brasileiro, listar o
   `.com.br` como pendente (passo 5). Ampliar numa chamada só, não em
   consultas pingadas.
3. **Disponibilidade em lote** pela ferramenta do conector Vercel. Só
   leitura: não reserva nada.
4. **Preço só dos livres:** compra, **renovação** e prazo mínimo. Calcular o
   **custo em 3 anos** e destacar renovação muito maior que o primeiro ano
   (caso real: `.io` a US$ 14,99 renovando a US$ 66,70; `.ai` com mínimo de
   2 anos). Primeiro ano barato com renovação cara é armadilha clássica.
5. **`.br`:** Vercel não registra. Checar em registro.br/RDAP ou marcar
   ⚪ não verificado, dizendo o que falta para confirmar.
6. **Apresentar:** tabela curta com 🟢 livre / 🔴 ocupado / ⚪ não
   verificado, custo de 3 anos e data/hora da consulta. Se houver decisão,
   mostrar as opções com a % do que o Muse faria em cada uma (preferência
   registrada do Denis), sem decidir por ele.
7. **Trava de compra:** só comprar com "sim, compra X" explícito, cotação
   mostrada antes e disponibilidade reconsultada na hora.

## Parte B — Checar domínio/site de lead (dor de abordagem)

1. A partir do diagnóstico de Oportunidades e dos dados do lead, classificar
   a presença: sem site; só Instagram/Facebook/Linktree/agregador; site
   próprio no ar; **site próprio fora do ar** (dor forte e visível — caso real
   de uma confeitaria da fila: "site temporariamente fora do ar", pedidos
   só por WhatsApp); domínio próprio sem site (registrado e parado).
2. Confirmar o estado na hora da checagem, não só pelo diagnóstico antigo:
   site responde? Redireciona para rede social? Certificado válido?
   Registrar o que foi observado e quando — diagnóstico é hipótese a
   confirmar na conversa, não veredito para acusar o lead.
3. Domínio próprio identificado vira duas hipóteses de abordagem, sempre
   marcadas como hipótese: (a) e-mail `compras@<domínio>` para o dono/braço
   direito, com `contato@<domínio>` de fallback se voltar; (b) dor de
   presença (site fora do ar/parado) como abertura da mensagem, uma dor por
   mensagem, frentes separadas.
4. E-mail publicado pelo próprio negócio (site, Instagram) vence o chute
   sempre. E-mail dado diretamente pelo negócio é fato; chute é chute.
5. Registrar no lead (`updateLead` no Space): domínio, estado do site,
   data da checagem, e-mail hipótese e resultado de qualquer envio aprovado
   (bounce, resposta, silêncio). Bounce não se testa reenviando.

## Parte C — Domínios da própria Stein

1. Conferir periodicamente: `steintechnology.com.br` e subdomínios em uso
   (ex.: `agentcontent.steintechnology.com.br`) respondem? DNS aponta para
   onde deveria? Certificado válido? E-mail do domínio com SPF/DKIM/DMARC
   saudáveis (DNS Doctor) para proposta não cair em spam?
2. Vencimento de domínio e renovação automática: avisar o Denis com
   antecedência quando uma checagem mostrar vencimento próximo; renovar é
   gasto — só com confirmação dele, como qualquer compra.
3. Domínio novo para produto (ex.: Loophoto, Fotoloop, Agent Content):
   Parte A inteira, incluindo proteger variações óbvias quando o Denis
   decidir — sem prometer lançamento de produto em incubação em página ou
   registro público.

## Entrega padrão

Tabela curta (domínio, status 🟢/🔴/⚪, compra, renovação, custo 3 anos ou
estado do site), data/hora da consulta, o que ficou não verificado e por
quê, e o próximo passo que depende do Denis. Número só o que a ferramenta
retornou; preço sem fonte não entra.

## O que esta skill nunca faz

- Comprar, renovar ou transferir domínio sem confirmação explícita.
- Afirmar disponibilidade, preço ou existência de e-mail sem consulta real.
- Tratar `compras@<domínio>` como endereço confirmado ou reenviar para
  testar bounce.
- Marcar `.br` como livre/ocupado sem checagem em registro.br/RDAP.
- Enviar e-mail ou mensagem para lead a partir da checagem, sem aprovação.
- Usar nome, logo ou símbolo de obra de terceiros em marca/domínio da Stein.
