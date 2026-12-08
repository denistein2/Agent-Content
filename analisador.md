# analisador.md — Algoritmo e heurísticas do Avaliador de Conteúdo

> Especificação do avaliador pré-publicação do Agent Content.
> Versão 1 — 08/12/2026. Base: comportamento implementado no Space Agent Content
> em dezembro de 2026. Qualquer implementação (Space, rebuild externo, agente)
> deve aplicar as mesmas regras para que um post seja avaliado igual em todo lugar.

## 1. O que o avaliador faz

Antes de um post ir ao ar, o avaliador estima duas chances, de 0 a 100:

| Eixo | Pergunta que ele responde |
|---|---|
| **Distribuição** | Qual a chance deste post se espalhar (views, alcance)? |
| **Cliente** | Qual a chance deste post trazer um cliente (comentário com palavra-chave → DM → conversa de venda)? |

O usuário **nunca vê os números**. Ele vê um **termômetro**:

| Nível | Regra | O que acontece |
|---|---|---|
| **Ruim** | qualquer eixo abaixo de 60 | **Não publica.** Botão bloqueado com 🔒, servidor recusa, agendamento pausa. |
| **Bom** | 60 a 79 nos dois eixos | Publica com aviso "tem certeza?". |
| **Excelente** | 80 ou mais nos dois eixos | Vai direto. |

## 2. Quando ele roda

- **Automático** ao abrir um post no editor.
- **Automático** depois de uma pausa na edição com texto novo.
- **Manual**, a qualquer momento, pelo botão de avaliação.
- O avaliador **avisa, não bloqueia** — exceto o Ruim, que trava a publicação
  (ver §1). Post fora do nicho é roteado para **Experimentos**, não punido.

## 3. O que ele avalia (heurísticas)

### 3.1 Gancho (primeira linha)

A primeira linha tem que ganhar a atenção por um destes três caminhos:

1. **Curiosidade** — abre uma lacuna ("Quanto custa uma tarefa feita por IA
   quando tu inclui o tempo de corrigir os erros dela?").
2. **Opinião forte** — uma posição que divide ("Sistema não salva empresa
   bagunçada").
3. **Número concreto** — um dado real e verificável.

Gancho genérico, lição de autoridade sem história e abertura morna derrubam
a Distribuição.

### 3.2 Alinhamento com o nicho e a missão

O nicho é **pequeno comércio e food service que precisa se organizar para
vender** (ERP, vitrine, CRM, conteúdo que vira conversa de venda).

- Post que fala a dor desse público (caixa, nota, cadastro, pedido,
  orçamento, atendimento) pontua em Cliente.
- Post de tema puro e abstrato (ex.: criptografia teórica, celular pessoal
  sem ligação com a loja) é marcado **fora do nicho** e cai em Cliente,
  mesmo com Distribuição boa.
- **Ponte para o nicho:** um tema de fora pode entrar se a primeira linha
  trouxer a dor do negócio (ex.: "Cadastro errado vira nota errada. E o
  caixa não fecha." → depois a criptografia como "fechadura dos dados").
- Post fora do nicho vai para **Experimentos** com hipótese e veredito;
  um experimento que vence pode virar formato fixo.

### 3.3 CTA e funil

O funil é: **post → comentário com palavra-chave → Denis ou Muse chama
no PV**. Nunca o contrário (nunca empurrar para o WhatsApp pela bio).

- Todo post precisa de um CTA com **palavra-chave** ("Comenta TEMPO que eu
  te chamo").
- O CTA tem que nascer da dor do post e **qualificar para software**: atrair
  quem tem o problema e é dono de loja/comércio, não só curioso.
- CTA que promete entrega no DM (ex.: "Comenta PROMPT que eu te mando um
  prompt") é desvio: prometer material sem existir oferta definida.
- CTA duplicado (a última parte do fio já termina com ele) não é anexado
  de novo em prévia, cópia, publicação ou agendamento.

### 3.4 Semelhança com os campeões

O avaliador compara o post com o histórico do caderno e os resultados
registrados. O que funcionou de verdade na conta @deniss.tech (dados de
dezembro de 2026):

- Ganchos de curiosidade, opiniões fortes e utilidade concreta carregam
  a conta; posts de pauta com lição de autoridade e links de perfil não
  convertem (cliques no link do perfil: 0 por dias seguidos).
- Campeões por visualizações (melhor marca do post):
  🥉 Bronze 100+, 🥈 Prata 500+, 🥇 Ouro 1.000+, 💠 Platina 10.000+,
  💎 Diamante 100.000+.
- A partir de **Bronze (100+)** o post vira campeão e pode gerar **V2**
  (nova versão com CTA), carrossel e vídeo. O post campeão nunca é editado;
  a V2 é um rascunho novo.

### 3.5 Sinais de alerta (red flags)

Qualquer um destes derruba a nota e pode travar o post:

- Número, métrica ou resultado **inventado** (nunca inventar).
- Notícia apresentada como confirmada sem verificação.
- Preço, prazo ou garantia sem oferta definida e validada.
- Depoimento sem autorização do autor.
- Promessa de entrega (prompt, material, calculadora) que não existe.
- Texto que depende de experiência real sem a confirmação do autor (ver §4).

## 4. A regra do ✋ (experiência real)

- Texto que depende de uma história ou experiência real do Denis ganha a
  marca **✋** e usa **[colchetes]** onde ele precisa completar.
- Post com ✋ **não vira Pronto nem publica** até ele tocar em
  "Confirmado por mim".
- O corretor automático e o avaliador **nunca limpam o ✋** nem preenchem
  os [colchetes] — só o Denis preenche com o caso real.
- Um post pode estar Bom no termômetro e mesmo assim travado pelo ✋
  (a trava do ✋ e a trava do Ruim são independentes).

## 5. Corretor automático ("Corrigir automaticamente")

- Reescreve gancho, corpo/fio e CTA a partir dos pontos do avaliador.
- Reavalia depois de cada rodada; repete **até 3 rodadas**, até Excelente
  ou até parar de melhorar o eixo mais fraco.
- **Guarda a melhor versão**; nunca piora o post.
- **Nunca inventa** fatos, fontes, números ou experiência; nunca limpa o ✋.
- O corretor pode desviar o tema para o nicho (ex.: trocar o assunto por
  rotina de ERP) — a correção precisa ser revisada: o tema do post manda,
  a ponte para o nicho vem depois.

## 6. Checklist verde

- Cada ponto do avaliador é **tocável**: o item corrigido fica verde com
  tachado, e a barra de progresso enche.
- A reavaliação marca em verde os problemas que sumiram e adiciona os
  novos pendentes; **nunca remove** um item já resolvido e **nunca desfaz**
  uma marcação manual do usuário.

## 7. Limites e tom (regras fixas)

- **Threads:** 500 caracteres por parte (usar partes de fio se passar).
- **Instagram:** 2.200 caracteres.
- **Tom:** "tu", direto, sem clichê de coach.
- **Pilares:** IA na prática, Bastidores da Stein, Varejo e software,
  Vendas e aprendizados reais.
- **Máximo de 3 posts planejados por dia** (aprendizado dos dados: a pauta
  de 8 slots não performou; o espontâneo carrega a conta).
- **Nada publica sozinho:** publicar no Threads pede confirmação do Denis
  em cada toque (botão Publicar e agendamento), além do cartão de
  aprovação do conector. O agendamento mostra o cartão na hora marcada.

## 8. Histórico de mudanças

| Data | Mudança |
|---|---|
| 06/12/2026 | Avaliador criado: 0–100 nos dois eixos, avisa sem bloquear. |
| 07/12/2026 | Termômetro Ruim/Bom/Excelente + trava de Ruim + corretor automático. Régua recalibrada para notas altas serem alcançáveis. |
| 08/12/2026 | Níveis de campeão Bronze/Prata/Ouro/Platina/Diamante; campeão passa a começar em 100+ views (antes 1.000+). |
| 08/12/2026 | Este documento (v1). |
