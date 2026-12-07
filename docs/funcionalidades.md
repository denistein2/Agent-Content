# Funcionalidades — Agent Content

> Fonte da verdade funcional. Cada seção descreve o que a aba faz, as regras
> de negócio e os limites honestos. Nada aqui inventa comportamento: o que
> está marcado como pendente/dependência é pendente de verdade.

## Menu (grupos)

A faixa longa de abas foi substituída por menu ☰ + breadcrumb "Grupo › Aba",
com grupos expansíveis. Ordem dentro do grupo pode ser alterada por
arrastar (segurar e arrastar, mouse ou toque).

- **Planejar** — Agenda, Calendário, Ideias, Sugestões
- **Criar** — Copywriting, Carrossel, Vídeo, Edição de vídeo
- **Publicar** — Resultados, Experimentos, Reaproveitar
- **Vender** — Leads, Comentários, Clientes, Campanhas, Produtos e Serviços
- **Medir** — Relatórios, Financeiro, Feedback
- **Ajustes** — Configurações, Integrações, Sites, Usuários, Suporte, Cadastros

## Agenda (Planejar)

- Lista de posts do dia/semana, com status (Ideia → Rascunho → Pronto →
  Publicado; Adiado/Cancelado), horário planejado e alertas de conflito.
- **Âncora diária 12:15** da série "Dia X de 31".
- **"+ Novo post"** abre o editor manual.
- **⚡ Piloto automático** no topo da Agenda: campo de ideia + canal +
  "Gerar post completo" → cria o post inteiro (gancho, 2 variações, corpo
  ou fio, CTA com palavra-chave, pilar/tópico validados, tudo dentro do
  limite do canal), já com o avaliador rodado, salvo como Rascunho do dia no
  horário-âncora, com ✋ quando depender de experiência real. Abre no editor
  para revisão. **Nada publica sozinho.**
- Lembrete diário 11:45 antes da âncora (não publica nem altera nada).

## Editor de posts

- Gancho + até 5 variações, partes do fio com contadores, CTA/palavra-chave,
  data/hora, status, ✋, série, origem, notas, aviso de conflito, prévia
  Threads/Instagram, copiar texto, salvamento automático.
- IDs legíveis: `TH-AAAAMMDD-HHMM` / `IG-AAAAMMDD-HHMM`.
- Seletor de produto: qual produto/serviço o post vende ("Nenhum" por padrão).
- **Publicar no Threads:** só aparece em post Pronto do Threads, com ✋
  confirmado. Modal mostra o texto exato; fio vai como cadeia de respostas
  com o CTA por último; aprovação do usuário é exigida; sucesso grava
  Publicado + link + hora de Brasília; falha mantém Pronto com erro visível.
- **Agendamento:** no horário agendado chega um cartão de confirmação; nada
  publica automaticamente.
- **Copiar texto:** copia fio + CTA; o CTA não se repete se o fio já termina
  com ele.

## Avaliador pré-post (termômetro)

Avalia todo post em dois eixos separados: **chance de distribuir** e
**chance de trazer cliente**. Avisa, nunca bloqueia por si só — quem decide
é o usuário (exceto a trava abaixo).

- **A avaliação roda automaticamente:** ao abrir o post no editor e após
  cada pausa de edição com texto novo. Não há botão "Avaliar".
- **Termômetro (sem números 0–100 na tela):**
  - **Ruim** — abaixo de 60 em qualquer eixo.
  - **Bom** — 60 a 79.
  - **Excelente** — 80+ nos dois eixos.
  - A régua é calibrada para nota alta ser alcançável de verdade (o 0–100
    antigo nunca chegava a 100 e travava perfeccionistas).
- **Checklist verde:** cada ponto do avaliador é tocável; item corrigido
  fica verde com tachado; barra de progresso; reavaliação marca
  automaticamente problemas que sumiram, adiciona novos pendentes, nunca
  remove resolvidos nem desfaz marcações manuais.
- **Trava de publicação:** post **Ruim não publica** — botão bloqueado com
  🔒 no editor, recusa no servidor e pausa no agendamento. Post Bom publica
  com aviso "tem certeza?". Excelente vai direto.
- **⚡ Corrigir automaticamente:** reescreve gancho, corpo/fio e CTA a
  partir dos pontos da avaliação e reavalia, em até 3 rodadas, até chegar a
  Excelente ou parar de melhorar — mantendo sempre a melhor versão. Regras:
  sem inventar fato, fonte ou experiência; sem limpar a marca ✋.
- Critérios: gancho, alinhamento com nicho/missão, CTA, semelhança com
  campeões e bandeiras vermelhas. Post fora do nicho vai para Experimentos
  em vez de ser punido.
- Sugestões de bio, comentário fixado e continuação após publicar.

## Campeões e Experimentos (Publicar)

- **Campeões:** post com mais de 1.000 views vira 🏆 e pode gerar V2 com CTA
  + opções de carrossel/vídeo.
- **Experimentos:** post fora do nicho pode ser marcado como experimento,
  com hipótese, vereditos e sugestões de novos experimentos. Experimento
  vencedor pode virar formato fixo.
- **Reaproveitar:** republicar/adaptar o que funcionou em outro canal.
- **Resultados:** contagens por post (sem nomes de comentaristas).

## Copywriting, Carrossel, Vídeo, Edição de vídeo (Criar)

- **Copywriting:** ganchos, legendas e CTAs; variações de tom; modelos por
  objetivo; pilares/tom configurados; limites de caracteres; ✋; um toque
  para rascunhar.
- **Carrossel:** origem em post do Space ou texto digitado; nº de slides;
  imagens enviadas ou geradas; paletas prontas/personalizadas; formatos
  feed/vertical/story; links de referência ilimitados para estilo visual.
  Geração copia só o estilo, **nunca texto, logo ou marca d'água**; link
  ilegível avisa e continua.
- **Vídeo:** durações 15/30/60/até 90 segundos; estilos cards animados/
  slideshow/narração; cores e links de referência. Nada publica sozinho; ✋
  vale aqui também.
- **Edição de vídeo:** cortar, juntar, legendas, formato vertical/quadrado
  e ajuste de duração; vídeo editado salvo para revisão e anexável ao post.
- **Importação de mídia (backlog):** importar carrossel/vídeo para melhorar
  de onde o cliente tiver — Drive, anexo de e-mail, upload do aparelho —
  não só link de referência. Incluir botão compartilhar e baixar.

## Leads (Vender)

- Funil: Novo → Comentou → Chamado no PV → Respondeu → Em conversa →
  Demonstração → Proposta → Cliente (+ Descartado com motivo). Ordem
  reordenável por arrastar; vale em todo lugar onde o funil aparece.
- Por lead: negócio, pessoa, @ ou telefone, origem, post de origem, data do
  primeiro contato, notas, produto de interesse.
- Exportar CSV (`;`, ordem fixa) e importar CSV ou lote em markdown, com
  dedupe e motivo de falha por linha.
- Botões por lead: Instagram/Threads (abrem o perfil — sem envio de DM
  dentro do sistema) e SMS (abre o app de mensagens com texto pré-preenchido).
  **Nada envia sozinho.**
- **Follow-up "Precisa cutucar":** seção no topo — leads em Chamado no PV,
  Respondeu ou Em conversa parados há 3+ dias (configurável), mais Comentou
  há 3+ dias sem ser chamado. Texto pronto no tom do dono, com copiar e SMS
  pré-preenchido. Lead sai da lista ao avançar ou responder.
- **Painel Oportunidades:** ver `docs/modelo-de-dados.md` (diagnóstico por
  canal + "O que oferecer" + diagnóstico automático na importação).

## Comentários (Vender)

Caixa de entrada de comentários de Threads/Instagram precisando de resposta:
post, comentarista, texto, resposta sugerida; resposta só com aprovação;
chamar no PV; marcar como resolvido.

## Clientes (Vender)

Cadastro completo (ver modelo de dados): nome, negócio/perfil, WhatsApp/
e-mail, usuário do Space vinculado, data de início, status (Em implantação/
Ativo/Inativo/Piloto), valor combinado e notas. Valor só aparece quando
registrado; senão "sob consulta, cada perfil tem o seu preço". Cada cliente
mostra resumo real do usuário vinculado ou "—". Lead que chega a Cliente
cria o registro automaticamente. Dono vê todos; cada usuário vê só o seu.

## Campanhas (Vender)

Lista de campanhas do Meta Business Manager e "Importar leads das campanhas"
para Leads com origem "Meta Ads", com dedupe. Sem campanha ativa de leads,
a aba diz isso honestamente em vez de mostrar zero.

## Produtos e Serviços (Vender)

Catálogo (ver modelo de dados): nome, tipo Produto/Serviço, preço, descrição,
categoria, foto opcional, ativo/inativo, quantidade simples em estoque (o
controle real fica no EstoqueControl/ERP). Criar/editar/desativar/excluir com
confirmação + Desfazer; busca e filtros. Editor de posts e formulário de lead
têm seletor de produto; cada produto mostra contagem de posts/leads ligados.

## Relatórios (Medir)

- Números reais de Threads e Instagram: resumo do dia vs. ontem, tabela por
  post, seguidores rumo a 100, posts novos vs. catálogo, funil de cliques no
  link, últimos 7 dias vs. 7 anteriores, campeões.
- Botão "Atualizar agora" + atualização automática noturna (~22:00).
- Métrica indisponível mostra "—", nunca zero.
- Nomes de métricas exatos: Views, Content interactions, Profile visits,
  Bio link taps, Viewers, Accounts engaged, Likes, Comments, Saves, Shares,
  Replies. Nunca usar "reach"; usar **Accounts reached**.

## Financeiro (Medir)

Cobranças por cliente (ver modelo de dados): implementação única ou
mensalidade recorrente, valor combinado, vencimento, status A receber/
Recebido/Vencido, "marcar recebido" carimba a data. Totais usam só valores
registrados; baldes vazios mostram "—". Começa vazio, sem valores de exemplo.

## Feedback (Medir)

1–5 estrelas + texto + nome/@ opcional + checkbox "Autorizo a Stein a usar
meu depoimento". Sem autorização, só interno. Após enviar, prepara texto
pronto para postar com @deniss.tech e oferece Copiar texto / Abrir Threads /
Abrir Instagram. Não posta nas contas do cliente nem finge que postou. O
dono vê todos os feedbacks e a média real de estrelas.

## Configurações (Ajustes)

- Questionário de diagnóstico antes de criar o Space de um cliente (o Space
  só inclui o que o cliente quer) + ajustes para adicionar/remover módulos
  depois — marca a opção, salva, o sistema atualiza. Módulos ocultos não
  apagam dados.
- Perfil/preferências editáveis; white-label por cliente (nome da marca,
  logo, cor primária).
- Prazo de follow-up de leads (padrão 3 dias).
- Lista de Skills com pedido de instalação por link do GitHub (o sistema não
  instala sozinho: a instalação é feita fora e a skill aparece depois; falha
  mostra o motivo).
- Lista de aceites de contrato/LGPD e de Termos de Piloto (com download do
  termo para assinatura via Clicksign/D4Sign).

## Integrações (Ajustes)

Cartões por ferramenta com status real: Threads, Instagram, Facebook, Gmail,
SMS disponíveis; WhatsApp honestamente "Sem conector"; Messenger não
conectado; Brevo/Mailchimp não conectados; Drive, Docs, GitHub, Dropbox,
Canva e Meta Business Manager conectados. Supabase e Vercel como não
conectados (conexão só pelo fluxo seguro). Ferramenta sem conexão oferece
"Solicitar conexão". Nada conecta dentro do Space. Sincronização com
Supabase, se conectada depois, copia dados para tabelas do dono; migrar o
armazenamento do Space para o Supabase é passo posterior.

## Sites (Ajustes)

Cliente monta um site dentro do produto (modelo: Studio Bella): serviços/
preços, profissionais, horários, botão de WhatsApp, endereço com link do
Maps, prévia antes de publicar. Hospedagem/domínio são passo separado e
devem ser informados, não escondidos.

## Usuários (Ajustes)

Multiusuário de agência: cadastrar usuários/clientes, trocar usuário ativo;
cada um vê só o seu conteúdo e configurações. O dono é o usuário principal
e os dados dele não se misturam com os dos outros.

## Suporte (Ajustes)

Formulário de ticket (título, descrição, upload de print, categoria,
prioridade, módulo/aba afetado, o que aconteceu vs. esperado, contato para
resposta). Lista com filtros de status/categoria, detalhe/histórico, status
Aberto → Em atendimento → Resolvido. Cada usuário vê só os seus tickets; o
dono vê todos. Enquanto o SSD não está ativo, tickets ficam com estado
honesto "Aguardando SSD".

## Cadastros (Ajustes)

Gerencia 7 listas de opções: Canais, Formatos, Pilares, Tópicos, Categorias
de produto/serviço, Categorias de ticket de suporte, Origens de lead.
Adicionar, renomear (tocar no nome), desativar por chave (some dos menus;
registros antigos mantêm o valor), arrastar para reordenar; excluir só
quando não usado — senão, aviso mostra onde/quantas vezes é usado e oferece
desativar. Mudanças valem na hora nos seletores. Padrões "Sem pilar",
"Sem tópico", "Nenhum" continuam existindo. Listas pertencem ao usuário ativo.

## Contrato/LGPD

Gate em tela cheia no primeiro acesso e quando a versão dos termos muda:
Termos de Uso + Aviso de Privacidade, nome confirmado, 2 checkboxes
obrigatórios e 1 opcional (comunicações). Sem aceite, o Space fica
bloqueado. Aceite registra quem, data/hora, versão dos termos, idioma e o
que foi aceito. Revogação bloqueia o uso de novo. Texto segue a LGPD e traz
nota de que um advogado deve revisar antes de uso com clientes reais.

## Piloto (regras comerciais)

- 10 vagas, 6 meses grátis, feedback via Space.
- Status "Piloto" com "Gratuito até" (início + 6 meses); contador X/10 com
  barra; trava na 11ª vaga.
- Financeiro bloqueia novas cobranças para pilotos no período gratuito (na
  interface e no servidor).
- Termo de Piloto: tela cheia antes de entrar (confidencialidade, proibição
  de copiar/recriar e de usar a inteligência do sistema, não concorrência
  durante o piloto + 12 meses). Texto é rascunho e precisa de revisão de
  advogado antes de uso real. Aceite registra nome, data/hora, versão do
  termo e idioma. Pilotos rodam com marca d'água, cópia/clique direito
  desativados e blur ao perder o foco (dificulta e identifica vazamento;
  não impede 100%).

## Línguas

Português padrão; inglês e espanhol no seletor do menu e em Configurações,
salvos por usuário. Tradução cobre shell do app, nomes das abas,
Clientes/Financeiro/Feedback por completo, gate de contrato nas 3 línguas;
datas/números seguem o idioma. Conteúdo escrito pelo usuário nunca é traduzido.

## Regras invioláveis (resumo)

1. Nunca inventar métricas ("—", nunca zero).
2. Nunca inventar experiência do usuário (✋).
3. Nada publica ou envia sem confirmação do usuário.
4. Cliente nunca vê "Muse" (texto, botões, endereço).
5. Nomes/@ só na aba Leads.
6. Excluir pede confirmação e oferece Desfazer.
7. Sistema nasce vazio, sem exemplos nem números fictícios.
8. Publicação no Threads: só post Pronto, com confirmação por toque + a
   aprovação do conector; nada automático.
9. DM: Instagram tem resposta privada oficial (1 por comentário, em até 7
   dias); Threads não tem API de DM — resposta pública + DM manual.
