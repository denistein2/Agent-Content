# AC-ROADMAP-2027 — Os 7 pilares de crescimento até dez/2027

- **Data:** 09/12/2026
- **Dono:** Denis Stein (Stein Technology)
- **Status:** proposta para discussão com o time. Nada aqui é compromisso até
  as decisões da seção 7 serem tomadas.
- **Origem:** carrossel "Capitão Confeito" (dono de doceria travado em 7
  pilares: marketing, branding, design, conteúdo, distribuição, automação e
  prova). A pergunta foi: o Agent Content resolve tudo isso? Resposta curta:
  **hoje não; a meta é resolver até o Natal de 2027.**

## 1. O que é "100%"

**Um negócio real (a doceria-âncora do ERP Food Control) rodando os 7
pilares pelos sistemas da Stein no Natal de 2027, com números reais para
virar case.**

Não é "100% em software". Foto do produto, embalagem, cadastro em app de
delivery e parceria com o café da esquina não viram código: entram como
**checklist guiado** dentro do produto, com o sistema lembrando e
acompanhando.

## 2. Onde cada pilar está hoje

Legenda: **Especificado** = está em `docs/funcionalidades.md` (veio do Muse),
mas ainda não foi reconstruído aqui. **Novo** = não existe nem na
especificação.

| # | Pilar | O que resolve no produto | Situação em 09/12/2026 |
|---|---|---|---|
| 1 | Marketing | Agenda, Piloto automático de posts, Campeões e Experimentos | Especificado. No código próprio: post é criado, mas não chega a "Publicado" (falta avaliador de IA) |
| 2 | Branding | Perfil de marca: posicionamento, promessa, tom de voz, cores | Parcial: white-label e tom existem; **perfil de marca é novo** |
| 3 | Design | Carrossel, vídeo, Produtos e Serviços com foto (cardápio) | Especificado + skill `carrossel-com-imagens` |
| 4 | Conteúdo | Editor, Copywriting, Avaliador pré-post e corretor | Especificado. Avaliador sem provedor de IA definido |
| 5 | Distribuição | Reaproveitamento entre redes, Sites (mini-site com WhatsApp e Maps), painel Oportunidades por canal | Especificado. Checklist de canais externos é novo |
| 6 | Automação | Follow-up "Precisa cutucar", Comentários com resposta sugerida | **Buraco principal:** atendimento no WhatsApp (cardápio, preço, prazo, encomenda, Pix) **é novo** e esbarra na regra inviolável 3 |
| 7 | Prova | Feedback: depoimento autorizado vira texto/post | Especificado |

## 3. Como o projeto se encaixa

```mermaid
flowchart TD
    subgraph AC["Agent Content"]
        direction LR
        MARCA["Perfil de marca<br/>pilar 2"]:::novo
        PLAN["Planejar e criar<br/>agenda, carrossel, vídeo<br/>pilares 1, 3, 4"]:::spec
        AVAL["Avaliador + corretor<br/>trava de qualidade"]:::spec
        PUB["Publicar com confirmação<br/>Threads, Instagram, Facebook"]:::spec
        MARCA --> PLAN --> AVAL --> PUB
    end

    PUB --> REDES(("Redes"))
    SITE["Sites + Maps<br/>pilar 5"]:::spec --> REDES
    REDES --> LEADS["Leads e comentários<br/>follow-up"]:::spec
    LEADS --> CRM["CRM parceiro"]:::ext
    LEADS --> ZAP["Agente de atendimento<br/>WhatsApp · pilar 6"]:::novo
    ZAP --> ERP["ERP Food Control<br/>encomenda, Pix, NFC-e"]:::erp
    ERP --> ENTREGA(("Entrega"))
    ENTREGA --> FEED["Feedback e depoimento<br/>pilar 7"]:::spec
    FEED -.-> VOLTA(["vira conteúdo:<br/>volta para o pilar 1"]):::spec

    classDef spec fill:#FFF3C9,stroke:#4A2C21,color:#4A2C21
    classDef novo fill:#FFD3E0,stroke:#C2275A,color:#4A2C21,stroke-width:3px
    classDef erp fill:#DDF3EF,stroke:#1F8A80,color:#4A2C21
    classDef ext fill:#EEEEEE,stroke:#777777,color:#333333,stroke-dasharray:4 3
```

Amarelo = especificado, falta reconstruir. Rosa com borda grossa = novo.
Verde-água = ERP Food Control (produto próprio, outro repositório).
Cinza tracejado = parceiro, fora do nosso código.

O ciclo fecha no pilar 7: cliente feliz vira depoimento, depoimento vira
conteúdo, conteúdo traz o próximo cliente.

## 4. Linha do tempo

```mermaid
gantt
    title Agent Content · 7 pilares até dez/2027
    dateFormat YYYY-MM-DD
    axisFormat %b/%y

    section Base
    Fechar PRs abertos e auditar o app        :b1, 2026-12-10, 2027-01-10
    Avaliador de IA e regra de publicação      :b2, 2026-12-15, 2027-01-31
    Pilotos liberados                          :milestone, m1, 2027-02-01, 0d

    section Criar
    Perfil de marca no cadastro                :c1, 2027-02-01, 2027-03-15
    Carrossel, vídeo e cardápio (Produtos)      :c2, 2027-02-01, 2027-03-31
    Leads, comentários e follow-up              :c3, 2027-02-15, 2027-03-31
    Revisão do app Meta (prazo da Meta)         :crit, c4, 2027-01-15, 2027-04-30

    section Distribuir
    Feedback e depoimento vira post             :p1, 2027-04-01, 2027-05-15
    Sites + Maps e checklist de canais          :p2, 2027-04-15, 2027-06-15
    Integração com o CRM parceiro               :p3, 2027-05-15, 2027-06-30
    Cadastro na API oficial do WhatsApp         :crit, p4, 2027-04-01, 2027-06-30

    section Automatizar
    Agente de atendimento no WhatsApp v1        :a1, 2027-07-01, 2027-09-30
    Encomenda no ERP Food Control (Pix, NFC-e)  :a2, 2027-09-01, 2027-11-15

    section Natal
    Campanha de Natal com os pilotos            :n1, 2027-11-15, 2027-12-24
    Natal 2027 · 7 pilares rodando              :milestone, m2, 2027-12-24, 0d
```

As barras vermelhas (`crit`) dependem de prazo de terceiros (Meta). Começam
cedo para não travar o trimestre seguinte. Até o app Meta ser aprovado,
publicar continua sendo copiar e colar.

## 5. Trimestre a trimestre

### Dez/2026 a jan/2027 · Base

- Fechar os PRs #1 a #12 (merge, ajuste ou fechar) e auditar cada tela como
  dono e como piloto de teste.
- Escolher o provedor do avaliador de IA (no servidor, nunca no navegador) e
  a regra de publicação para post sem avaliação.
- **Pronto quando:** um post sai de rascunho e chega a "Publicado" com
  avaliação, e um piloto de teste não enxerga dado de outro.
- **À venda:** vaga de piloto (10 vagas, 6 meses grátis) e serviço de
  conteúdo feito pela Stein usando o próprio Agent Content.

### T1 2027 (fev a mar) · Criar e vender

- Perfil de marca no cadastro: posicionamento em uma frase, promessa, tom de
  voz, cores. Todo post gerado lê esse perfil.
- Carrossel, vídeo e Produtos e Serviços com foto (cardápio).
- Leads, Comentários e Follow-up "Precisa cutucar".
- **Pronto quando:** um piloto planeja, cria e publica uma semana inteira
  sem sair do sistema (com confirmação em cada post).

### T2 2027 (abr a jun) · Prova e distribuição

- Feedback: depoimento autorizado vira post com um clique.
- Sites (mini-site com botão de WhatsApp e endereço no Maps) e checklist de
  canais externos: perfil no Google, app de delivery, parcerias.
- Leads sincronizando com o CRM parceiro.
- Iniciar o cadastro na API oficial do WhatsApp (aprovação e custo de uso).
- **Pronto quando:** um piloto tem depoimentos publicados e um mini-site no
  ar, e cada lead aparece no CRM.

### T3 2027 (jul a set) · Automação

- Agente de atendimento no WhatsApp, v1: responde cardápio, preço, prazo e
  anota a encomenda **só com o que está cadastrado em Produtos e Serviços**.
  Encomenda e pagamento são confirmados pelo dono ou pelo sistema de
  pagamento, nunca pela IA sozinha. Depende da decisão D1.
- **Pronto quando:** a doceria-âncora atende uma semana de pedidos pelo
  agente, com o dono entrando só para fechar.

### T4 2027 (out a dez) · Automação completa e prova final

- Encomenda cai no ERP Food Control: produção, Pix e NFC-e.
- Campanha de Natal 2027 com os pilotos, usando os 7 pilares.
- **Pronto quando:** a doceria-âncora fecha o Natal com os 7 pilares rodando,
  e os números (reais, vindos das APIs ou digitados) viram o case de 2028.

## 6. Regras do roadmap

1. **Nenhuma frente nova até dez/2027.** Tudo sai do que já existe: Agent
   Content, LeadGen, ERP Food Control e o CRM parceiro.
2. **Cada trimestre tem algo à venda.** O caixa de um trimestre paga o
   seguinte.
3. **Um pilar novo por vez.** Pilar só sai do "em construção" quando o
   critério de pronto do trimestre for cumprido com um piloto real.
4. **As regras invioláveis do README valem para todos os módulos novos**,
   inclusive o agente de atendimento (ver D1).

**Papéis (proposta, confirmar com o time):** Denis no produto, conteúdo e
vendas; Gabriel como PO (backlog e critérios de aceite); Antonio no
desenvolvimento da automação e das integrações; Bruno no comercial e no ERP.
O gargalo provável é horas de desenvolvimento por semana: fechar horas fixas
antes de abril.

## 7. Decisões pendentes

| ID | Decisão | Por que importa |
|---|---|---|
| D1 | Como o agente de atendimento convive com a regra 3 ("nada envia sozinho") | Sem essa decisão o pilar 6 não existe. Proposta: exceção escrita só para respostas a partir de dados cadastrados (cardápio, preço, prazo), com passagem para humano em todo o resto |
| D2 | Doceria/food service vira público principal ou vertical? | O README fala em prestadores de serviço e agências; o ERP Food Control puxa para food service |
| D3 | Agente de atendimento é módulo do Agent Content ou produto separado? | Muda preço, contrato e repositório |
| D4 | Provedor do avaliador de IA | Bloqueia o "Publicado" hoje |
| D5 | Preço do plano | O README registra R$ 497/mês, com pontos ainda pendentes de confirmação; validar com os pilotos |

## 8. Riscos

- **Prazo de terceiros:** revisão do app Meta e aprovação da API do
  WhatsApp não dependem da gente.
- **Escopo:** 7 pilares em 13 meses com time pequeno. Se um trimestre
  atrasar, o corte é no T4 (ERP), nunca na qualidade da Base.
- **Promessa pública maior que o produto:** o carrossel promete "o agente
  que eu faria para a sua doceria". Até o T3, a entrega dessa promessa é um
  diagnóstico dos 7 pilares + lista de espera, não um agente rodando.
