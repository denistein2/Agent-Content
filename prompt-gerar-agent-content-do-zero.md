# Prompt — Gerar o Agent Content do zero

> **Como usar:** copia este prompt inteiro e cola no Muse da pessoa que vai
> usar o Agent Content (no aplicativo do Muse, na conta dela). Antes de
> colar, preenche a seção **DADOS DA PILOTO** com as respostas dela ao
> questionário de diagnóstico. O Muse constrói o Space na conta dela, do
> zero, configurado com os dados dela.
>
> **Por que do zero:** um Space mora na conta de quem o criou — não dá para
> compartilhar o Space do Denis para dentro do Muse de outra pessoa. Cada
> piloto precisa do seu próprio Space, construído na conta dela. Este prompt
> é a receita completa para isso.
>
> Fonte da verdade: repositório `denistein2/Agent-Content`
> (`README.md`, `docs/funcionalidades.md`, `docs/modelo-de-dados.md`,
> `docs/design-tokens.md`, `analisador.md`).

---

## DADOS DA PILOTO (preencher antes de colar)

```text
Nome da piloto:
Negócio / perfil:
@ no Threads:
@ no Instagram:
O que ela vende (produtos/serviços):
Pilares de conteúdo (3 a 5):
Tópicos que ela cobre:
Idioma: pt-BR
Plano: Piloto — 6 meses grátis
```

---

## O PROMPT (copiar daqui para baixo)

Constrói para mim o **Agent Content**, um aplicativo de gestão de conteúdo
e vendas para quem posta nas redes e vende no direct (PV). Ele é o meu
caderno de conteúdo, CRM de leads e painel de vendas em um só lugar.

**Funil do produto:** post → comentário com palavra-chave → chamada no PV
(direct) → lead → demonstração → proposta → cliente.

**Rede principal:** Threads. **Reaproveitamento:** Instagram. Facebook
também conectado.

**Tom:** fala com "tu", direto, sem clichês de coach. Textos em pt-BR.
**Fuso horário:** Brasília.

### Meus dados

Usa os dados da seção DADOS DA PILOTO acima para configurar: meu nome,
meu negócio, minhas contas (@ no Threads e no Instagram), meus pilares,
meus tópicos e meus produtos/serviços. O sistema nasce **vazio** de posts,
leads e números — sem dados de exemplo, sem posts fictícios, sem métricas
inventadas.

### Estrutura — menu por grupos

Menu ☰ + breadcrumb "Grupo › Aba", grupos expansíveis, ordem arrastável:

- **Planejar** — Agenda, Calendário, Ideias, Sugestões, Virais
- **Criar** — Copywriting, Carrossel, Vídeo, Edição de vídeo
- **Publicar** — Resultados, Experimentos, Reaproveitar
- **Vender** — Leads, Comentários, Clientes, Campanhas, Produtos e Serviços
- **Medir** — Relatórios, Financeiro, Feedback
- **Ajustes** — Configurações, Integrações, Sites, Usuários, Suporte, Cadastros

### Agenda e editor de posts

- Lista de posts do dia/semana com status Ideia → Rascunho → Pronto →
  Publicado (também Adiado/Cancelado), horário planejado e alertas de
  conflito. Âncora diária às 12:15.
- Botão "+ Novo post" abre o editor manual.
- **Piloto automático** no topo da Agenda: campo de ideia + canal +
  "Gerar post completo" — cria o post inteiro (gancho, 2 variações, corpo
  ou fio, CTA com palavra-chave, pilar/tópico validados, dentro do limite
  do canal), já com o avaliador rodado, salvo como Rascunho do dia no
  horário-âncora, com ✋ quando depender de experiência real. Abre no
  editor para revisão. **Nada publica sozinho.**
- Editor: gancho + até 5 variações, partes do fio com contadores,
  CTA/palavra-chave, data/hora, status, ✋, série, origem, notas, aviso de
  conflito, prévia Threads/Instagram, copiar texto, salvamento automático.
- IDs legíveis: `TH-AAAAMMDD-HHMM` / `IG-AAAAMMDD-HHMM`.
- Seletor de produto: qual produto/serviço o post vende ("Nenhum" por
  padrão).
- **Publicar no Threads:** só aparece em post Pronto do Threads, com ✋
  confirmado. Modal mostra o texto exato; fio vai como cadeia de respostas
  com o CTA por último; pede minha confirmação por toque; sucesso grava
  Publicado + link + hora de Brasília; falha mantém Pronto com erro
  visível.
- **Agendamento:** no horário agendado chega um cartão de confirmação;
  nada publica automaticamente.
- **Copiar texto:** copia fio + CTA; o CTA não se repete se o fio já
  termina com ele.
- Limites: Threads 500 caracteres por parte (usar fio se passar);
  Instagram 2.200 caracteres. Máximo de 3 posts planejados por dia.

### Avaliador pré-post (termômetro) — o coração do sistema

Avalia todo post em **dois eixos, de 0 a 100**: chance de distribuir
(espalhar) e chance de trazer cliente. Eu **nunca vejo os números** — vejo
um termômetro:

- **Ruim** — abaixo de 60 em qualquer eixo. **Não publica:** botão
  bloqueado com 🔒, servidor recusa, agendamento pausa.
- **Bom** — 60 a 79 nos dois eixos. Publica com aviso "tem certeza?".
- **Excelente** — 80+ nos dois eixos. Vai direto.

A avaliação roda automaticamente ao abrir o post no editor e após cada
pausa de edição com texto novo.

**Heurísticas de avaliação:**

1. **Gancho (primeira linha):** tem que ganhar a atenção por curiosidade,
   opinião forte ou número concreto e verificável. Gancho genérico e lição
   de autoridade sem história derrubam a distribuição.
2. **Alinhamento com o nicho:** o post tem que falar a dor de quem compra
   (o meu público e o meu negócio). Tema puro e abstrato, sem ligação com
   o negócio, é marcado fora do nicho e cai em Cliente — mesmo com boa
   distribuição. Um tema de fora pode entrar se a primeira linha trouxer a
   dor do negócio.
3. **CTA e funil:** todo post precisa de CTA com palavra-chave ("Comenta
   TEMPO que eu te chamo"). O CTA tem que nascer da dor do post e
   qualificar para venda. Nunca prometer entrega no DM (prompt, material,
   calculadora) que não existe.
4. **Semelhança com os campeões:** compara com meu histórico — o que
   funcionou de verdade (ganchos de curiosidade, opiniões fortes,
   utilidade concreta).
5. **Sinais de alerta:** número ou resultado inventado, notícia não
   verificada, preço/prazo/garantia sem oferta definida, depoimento sem
   autorização, promessa de entrega inexistente — derrubam a nota.

**Checklist verde:** cada ponto do avaliador é tocável; item corrigido
fica verde com tachado; barra de progresso; a reavaliação marca
automaticamente os problemas que sumiram, adiciona novos pendentes, nunca
remove um item resolvido e nunca desfaz minha marcação manual.

**Corrigir automaticamente:** reescreve gancho, corpo/fio e CTA a partir
dos pontos da avaliação e reavalia, em até 3 rodadas, até Excelente ou
até parar de melhorar — guardando sempre a melhor versão. Regras: nunca
inventar fato, fonte, número ou experiência; nunca limpar a marca ✋; o
tema do post manda — a ponte para o nicho vem depois, sem trocar o
assunto.

**Regra do ✋ (experiência real):** texto que depende de uma história ou
experiência real minha ganha a marca ✋ e usa [colchetes] onde eu preciso
completar. Post com ✋ não vira Pronto nem publica até eu tocar em
"Confirmado por mim". O corretor e o avaliador nunca limpam o ✋ nem
preenchem os [colchetes].

**Campeões:** post com 100+ views vira campeão (Bronze 100+, Prata 500+,
Ouro 1.000+, Platina 10.000+, Diamante 100.000+, pela melhor marca) e pode
gerar V2 com CTA + carrossel/vídeo. O post campeão nunca é editado; a V2
é um rascunho novo.

**Experimentos:** post fora do nicho vai para Experimentos com hipótese,
vereditos e sugestões de novos experimentos, em vez de ser punido.
Experimento vencedor pode virar formato fixo.

**Virais:** aba para buscar posts de outras contas bombando no Threads
por tema (ou meus tópicos/pilares se vazio), mostrando autor, texto, link
e só números reais ("—" quando falta). "Postar parecido" escreve um post
novo na minha voz, mesmo tema e tipo de gancho, sem copiar o texto, salva
no caderno e inicia a publicação pelo fluxo normal com confirmação.

**Sugestões após publicar:** bio, comentário fixado e continuação.

### Leads (CRM)

- Funil: Novo → Comentou → Chamado no PV → Respondeu → Em conversa →
  Demonstração → Proposta → Cliente (+ Descartado com motivo). Ordem
  reordenável por arrastar; vale em todo lugar onde o funil aparece.
- Por lead: negócio, pessoa, @ ou telefone, origem, post de origem, data
  do primeiro contato, notas, produto de interesse.
- **Fila de trabalho:** leads Novo intocados ficam no topo em ordem de
  chegada; leads chamados, movidos de estágio ou descartados vão para o
  fim. A exportação CSV segue a mesma ordem.
- Exportar CSV (`;`) e importar CSV ou lote em markdown, com dedupe e
  motivo de falha por linha.
- Botões por lead: Instagram/Threads (abrem o perfil — sem envio de DM
  dentro do sistema) e SMS (abre o app de mensagens com texto
  pré-preenchido). **Nada envia sozinho.**
- **Follow-up "Precisa cutucar":** leads em Chamado no PV, Respondeu ou
  Em conversa parados há 3+ dias (configurável), mais Comentou há 3+ dias
  sem ser chamado. Texto pronto no meu tom, com copiar e SMS
  pré-preenchido. Lead sai da lista ao avançar ou responder.
- **Painel Oportunidades:** diagnóstico por canal (Site, Instagram,
  Threads, Facebook, Google Maps) com situação OK / fraco / não tem /
  não verificado + "O que oferecer". Só números realmente observados; o
  que não dá para confirmar fica "não verificado", nunca inventado.
- Cada lead tem campo de e-mail, botão de copiar e link de compor no
  Gmail com destinatário/assunto/corpo pré-preenchidos.

### Comentários, Clientes, Campanhas, Produtos

- **Comentários:** caixa de entrada de comentários precisando de
  resposta (post, comentarista, texto, resposta sugerida); resposta só
  com aprovação; chamar no PV; marcar como resolvido.
- **Clientes:** nome, negócio/perfil, WhatsApp/e-mail, usuário vinculado,
  data de início, status (Em implantação / Ativo / Inativo / Piloto),
  valor combinado e notas. Valor só aparece quando registrado; senão "sob
  consulta, cada perfil tem o seu preço". Lead que chega a Cliente cria o
  registro automaticamente.
- **Campanhas:** lista de campanhas do Meta Business Manager e "Importar
  leads das campanhas" para Leads com origem "Meta Ads", com dedupe. Sem
  campanha ativa, a aba diz isso honestamente em vez de mostrar zero.
- **Produtos e Serviços:** catálogo (nome, tipo Produto/Serviço, preço,
  descrição, categoria, foto opcional, ativo/inativo, quantidade simples
  em estoque). Criar/editar/desativar/excluir com confirmação + Desfazer;
  busca e filtros. Editor de posts e formulário de lead têm seletor de
  produto.

### Relatórios, Financeiro, Feedback

- **Relatórios:** números reais de Threads e Instagram — resumo do dia
  vs. ontem, tabela por post, seguidores rumo à meta, posts novos vs.
  catálogo, funil de cliques no link, últimos 7 dias vs. 7 anteriores,
  campeões. Botão "Atualizar agora" + atualização automática noturna.
  Métrica indisponível mostra "—", nunca zero. Nunca usar "reach"; usar
  **Accounts reached**.
- **Financeiro:** cobranças por cliente (implementação única ou
  mensalidade recorrente, valor combinado, vencimento, status A receber /
  Recebido / Vencido, "marcar recebido" carimba a data). Totais usam só
  valores registrados; baldes vazios mostram "—". Começa vazio.
- **Feedback:** 1–5 estrelas + texto + nome/@ opcional + checkbox
  "Autorizo a Stein a usar meu depoimento". Sem autorização, só interno.
  Após enviar, prepara texto pronto para postar e oferece Copiar texto /
  Abrir Threads / Abrir Instagram. Não posta nas contas do cliente nem
  finge que postou.

### Configurações, Integrações, Sites, Usuários, Suporte, Cadastros

- **Configurações:** questionário de diagnóstico antes de criar o Space
  de um cliente (o Space só inclui o que o cliente quer) + ajustes para
  adicionar/remover módulos depois — marca a opção, salva, o sistema
  atualiza. Perfil/preferências editáveis; white-label por cliente (nome
  da marca, logo, cor primária). Prazo de follow-up de leads (padrão 3
  dias).
- **Integrações:** cartões por ferramenta com status real (Threads,
  Instagram, Facebook, Gmail, SMS disponíveis; WhatsApp honestamente
  "Sem conector"). Nada conecta dentro do Space.
- **Sites:** o cliente monta um site dentro do produto (serviços/preços,
  profissionais, horários, botão de WhatsApp, endereço com link do Maps,
  prévia antes de publicar).
- **Usuários:** multiusuário — cada um vê só o seu conteúdo; o dono vê
  tudo.
- **Suporte:** formulário de ticket (título, descrição, print, categoria,
  prioridade, módulo afetado, o que aconteceu vs. esperado, contato).
  Status Aberto → Em atendimento → Resolvido. Enquanto o Stein Service
  Desk não está ativo, tickets ficam "Aguardando SSD".
- **Cadastros:** gerencia 7 listas (Canais, Formatos, Pilares, Tópicos,
  Categorias de produto/serviço, Categorias de ticket, Origens de lead):
  adicionar, renomear, desativar, reordenar; excluir só quando não usado.

### Contrato/LGPD e Piloto

- Gate em tela cheia no primeiro acesso e quando a versão dos termos
  muda: Termos de Uso + Aviso de Privacidade, 2 checkboxes obrigatórios
  e 1 opcional (comunicações). Sem aceite, o Space fica bloqueado. Aceite
  registra quem, data/hora, versão dos termos e idioma.
- **Piloto:** 10 vagas, 6 meses grátis, status "Piloto" com "Gratuito
  até" (início + 6 meses), contador X/10 com barra, trava na 11ª vaga.
  Financeiro bloqueia novas cobranças para pilotos no período gratuito.
  Termo de Piloto com confidencialidade, proibição de copiar/recriar e de
  usar a inteligência do sistema, não concorrência durante o piloto + 12
  meses.

### Línguas e visual

- Português padrão; inglês e espanhol no seletor. Conteúdo escrito pelo
  usuário nunca é traduzido.
- Cores: fundo claro `#F5F7FA` / escuro `#0B0D12`; cartões `#FFFFFF` /
  `#151922`; azul de ação `#1F5EFF`. Mobile-first; menu por grupos.
- **White-label:** o cliente nunca vê "Muse" — nada de Muse no texto,
  nos botões e nem no endereço.

### Regras invioláveis

1. Nunca inventar métricas. Campo vazio mostra "—", nunca zero.
   Cálculos usam só números digitados ou vindos da API real.
2. Nunca inventar experiência do usuário (✋).
3. Nada publica ou envia sozinho. Tudo exige confirmação na tela.
4. O cliente nunca vê "Muse".
5. Nomes/@ só na aba Leads. Resultados mostram só contagens.
6. Excluir pede confirmação e oferece Desfazer. Tudo persiste.
7. O sistema nasce vazio, sem exemplos nem números fictícios.
8. Publicação no Threads: só post Pronto, com confirmação por toque +
   a aprovação do conector; nada automático.
9. DM: Instagram tem resposta privada oficial (1 por comentário, em até
   7 dias); Threads não tem API de DM — resposta pública + DM manual.

### Depois de construir, verifica comigo

Confere cada item e me diz o que ficou faltando: menu por grupos
funcionando, Agenda com âncora 12:15, editor com avaliador e termômetro,
trava de Ruim, corretor automático, Leads com funil e Oportunidades,
Relatórios com "—" onde não há dado, Financeiro vazio, gate de
contrato/LGPD e termo de piloto. Não inventa dados para passar na
verificação.

---

## FIM DO PROMPT
