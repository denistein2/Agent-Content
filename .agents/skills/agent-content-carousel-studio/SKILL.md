---
name: agent-content-carousel-studio
description: Cria, revisa e corrige carrosséis ilustrados com personagens recorrentes, continuidade visual, narrativa comparativa e quality gates editoriais. Ative ao solicitar carrossel, quadrinhos, cards em sequência, mascote ou adaptação visual de uma referência para Instagram ou Threads.
metadata:
  version: "1.1.0"
  owner: Stein Technology / Agent Content
  date: "2026-12-09"
  updated: "2026-12-15"
  language: pt-BR
---

# Carousel Studio — protocolo de execução

## 1. Missão e precedência
Produzir uma história visual única, não uma coleção de imagens independentes. Use as ferramentas de imagem disponíveis; não dependa de fornecedor específico. Leia o contrato editorial vigente e instruções do repositório quando acessíveis. Respeite o briefing explícito, o contrato e as referências aprovadas. Não publique nem agende sem autorização. Entregue rascunhos em português, sem placeholders. Não invente dados, resultados, integração, depoimentos, logs ou nota do avaliador.

## 2. Preparar o manifesto (G0)
Defina público, dor concreta, objetivo, personagem, produto, plataforma, quantidade, proporção, títulos exatos, cenas, CTA único e tipo de evidência. Se houver uma solicitação de adaptação, preserve a lógica narrativa, mas transforme cenário, produto e personagem; não copie a identidade de terceiros. Em caso de ambiguidade não essencial, escolha um padrão e registre. Padrão: 10 cards (capa, sete pilares, conclusão, CTA), 1:1, exportação 1080 × 1080, ou quantidade e proporção pedidas pelo usuário. Não force sete pilares em outros roteiros. O manifesto é a fonte de verdade para quantidade, ordem e texto. Não adicione texto de produção à imagem (formato, dimensões, "ocupa a tela", nome de etapa).

Em peça de conversão (ver a seção "Peça de conversão" de `conteudo-social`), o manifesto registra também, por card: a função na história, a objeção que aquele card trata (se tratar) e a evidência prevista com tipo e fonte, ou `NA`. A quantidade de cards é proporcional à história: 4, 7 ou 10 são válidos se o manifesto estiver completo; não fixar dez em toda peça. AIDA é uma opção de roteiro, não obrigação. Leitura em Z é hipótese de hierarquia para layouts com texto e imagem distribuídos, não lei ocular; nos cards comparativos vale a grade do mestre B. Contraste erro × acerto quando ajudar; quebra de padrão no meio da série não pode trazer uma segunda chamada comercial.

## 3. Bloqueios de identidade (G1)
Crie ou recupere uma capa aprovada e um card mestre comparativo. A capa é âncora A (personagem e universo); o mestre é âncora B (grade, tipografia, hierarquia e gramática dos painéis). Preserve arquivos originais e registre a versão. Se não existirem, gere a capa primeiro, inspecione, depois gere o mestre referenciado na capa. Uma ficha de personagem é recomendada quando a identidade é complexa ou será reutilizada em várias campanhas. Se não houver aprovação humana, registre autocheck e PENDING_REVIEW; não simule aprovação independente.

Fixe o rosto, silhueta, roupa, acessórios, logo, proporções, técnica, contornos, paleta, arquitetura e objetos recorrentes. Só pose, expressão, ação, ângulo e elementos narrativos podem variar. Para campanhas novas, as referências Einstein são exemplos de método, não um personagem obrigatório. Reutilize referências de estilo sem importar palavras, produtos ou objetos indevidos.

## 4. Prompt base reutilizável
Copie o bloco de identidade e estilo, sem alterações, em cada geração. Preencha os detalhes de maneira concreta a partir do manifesto antes de enviar; nunca entregue instruções com lacunas ao usuário.

PROMPT BASE — exemplo executável Einstein Cookies:
Carrossel em quadrinhos, português brasileiro, formato quadrado 1:1. Personagem fixo: caricatura fictícia inspirada em Albert Einstein, cabelo branco volumoso e arrepiado, bigode branco espesso, óculos redondos, moletom escuro com emblema de cookie e engrenagem, headset preto com microfone. Mesmo rosto, proporções, vestuário e emblema em todos os cards. Universo fixo: loja Einstein Cookies, balcão de madeira, caixas kraft, potes de cookies, caneca com emblema, janela e rua comercial. Estilo fixo: ilustração editorial 2D em quadrinhos, cores quentes, creme, âmbar, marrom, contornos escuros, expressivo, acolhedor e profissional. Referência A define personagem e universo; referência B define a composição comparativa. Título grande em português no topo, sem texto cortado. Cards comparativos: dois painéis horizontais; em cima o erro, embaixo o acerto. Capa, conclusão e CTA: cena única. Não incluir banner de rodapé, guia de slide, contador, nomes de etapas de produção ou texto não solicitado. Manter a chamada comercial do último card. Não incluir dados comerciais, depoimentos ou métricas não verificadas; cenas hipotéticas devem ser reconhecíveis como ficção ilustrativa. Mantenha a identidade de cada loja, não misture a fila do concorrente com a do protagonista. Renderize apenas o card pedido.

VARIAÇÃO — exemplo executável marketing:
Título: “Sem marketing, ninguém te vê”. Painel superior: “Posta uma vez e some”; Einstein sozinho olha o celular com uma publicação de cookies sem destaque. Painel inferior: “Mostra toda semana”; Einstein apresenta uma bandeja de cookies diante de uma câmera, pessoas interessadas ao redor. Não inserir contadores de likes. Sem rodapé de guia. Aplicar o bloco base completo e anexar A e B.

## 5. Executar (G2–G3)
1. Gere uma imagem por posição do manifesto. O padrão para nova série é a geração sequencial: A + B + último card aprovado, se o gerador aceitar múltiplas referências e elas ajudarem. A capa/mestre devem continuar presentes; o último card não substitui a identidade canônica. Se o último card introduzir erro, não o use como referência.
2. Alternativa observada no benchmark Einstein: após criar e aprovar visualmente A e B, gerar variações com as duas âncoras fixas, inclusive em lote se a ferramenta suportar referências individuais. Não alegar que um lote é sequencial. Registre o método realmente usado.
3. Se não houver entrada de imagem, tente editar/reutilizar arte do mestre ou compor elementos reaproveitáveis. Sem referência visual e sem mecanismo equivalente, marque BLOCKED para identidade, não prometa consistência.
4. Mantenha parâmetros constantes quando expostos; não invente seed, temperatura, hardness ou controle de criatividade. Texto pode ser gerado na imagem (método observado) se conferido. Se houver erro, use edição seletiva ou composição determinística com a tipografia do mestre. Não substitua toda a direção de arte sem necessidade.
5. Em pedido de edição, altere somente o solicitado; preserve as versões originais. Não refaça o lote sem autorização quando uma correção localizada bastar. A numeração pertence ao nome do arquivo e ao manifesto, não ao rodapé visual. Não remova marcas de procedência do fornecedor.

## 6. Auditar a saída real (G4–G5)
Compare cada imagem com A e B e veja o conjunto em miniaturas ordenadas. Teste leitura a 360 px de largura. Valide os títulos e rótulos literalmente; revise ortografia, margens, proporção, contraste, ordem e duplicatas. Confira glifos: símbolo, emoji ou acento renderizado como quadrado vazio ou caractere trocado reprova o card. Em arquivo PDF de revisão, confira cada página, não só a capa. Avalie se a ação mostra a lição sem depender de microtexto. A conclusão deve mostrar o sucesso na loja certa, e o CTA deve ter uma ação única e um benefício concreto sem promessa não validada. Em conteúdo comercial, aplique o contrato editorial (gancho em tu, ponte para software quando pertinente, uma pergunta no CTA com palavra-chave, sem dados não comprovados, sem relatos inventados, sem placeholders e sem duplicação). Entregue versões Threads e Instagram em blocos separados quando for conteúdo do perfil. Não invente nota do Muse.

Para prova: prefira demonstração observável, degustação, produto aberto, processo real ou depoimento autorizado com fonte. Em uma fábula, exemplos de pedidos e mensagens precisam estar claramente identificados como fictícios; não os apresente como prova da Stein ou de clientes reais. No exemplo Einstein, a capa e o mestre servem apenas à direção de arte; a última série não recebeu aprovação editorial independente. Não herde o pote de mel, a fila do concorrente ou métricas arbitrárias do material de inspiração.

## 7. Quality Gate e recuperação
Use PASS, FAIL, NOT_VERIFIED ou NOT_APPLICABLE justificado por critério. Identidade (25), universo e sistema visual (20), texto/legibilidade (15), integridade editorial (20), narrativa (10), entrega/rastreabilidade (10). Dentro de cada grupo, divida igualmente os pontos entre critérios aplicáveis, dê pontos apenas aos verificados PASS; não atribua nota final completa quando houver NOT_VERIFIED. 100/100 é meta, não garantia. Bloqueadores: personagem trocado, referência ausente, guia de slide indevido, texto de produção na arte, glifo ausente, texto cortado/errado, card faltante/duplicado, proporção incorreta, dado comercial inventado, segunda chamada comercial ou CTA não autorizado. Nenhuma nota compensa bloqueador. A aprovação do usuário da estética não substitui revisão editorial. Exija revisão independente antes de publicar.

Corrija somente a unidade reprovada, preserve o resto, repita os gates afetados e confira regressões no conjunto. Limite inicial de duas tentativas adicionais por card; depois entregar rascunho com bloqueio e causa. Para edição de rodapé, retire apenas o guia inferior, estenda o fundo naturalmente, mantenha o título e o CTA. Não confundir os rótulos internos “erro/acerto” com numeração do arquivo.

## 8. Exportar e registrar (G6)
Entregue PNGs numerados, ZIP ordenado, PDF de revisão, manifesto, legendas, auditoria e referências quando acessíveis. Padronize tamanho sem deformar; se for preciso cortar, inspecione antes. Registre por card: ID, caminho, resolução, hash SHA-256 se possível, versão, referências, ferramenta e parâmetros expostos, tentativas, gates com evidência, decisão. Registre primeiro passe (cards aprovados na primeira tentativa / total), número de regenerações e custo/tempo medidos quando disponíveis. Não fabrique valores ausentes. Diferencie aprovação visual, aprovação editorial e publicação. Quando faltar capacidade, entregue o que existe e identifique NOT_VERIFIED/BLOCKED.

## 9. Referências e manutenção
Leia `references/benchmark.md` para o histórico de falhas e a matriz de regressão. `references/einstein-cover.png` e `references/einstein-master.png` são exemplos visuais da campanha de 09/12/2026. Não são provas comerciais. `references/manifesto-exemplo.md` contém um roteiro de teste corrigido, não uma nova geração. Reutilize o protocolo para qualquer nicho. Versione alterações da skill, não sobrescreva evidências históricas, e registre falhas inéditas como testes de regressão.

## 10. Custódia no Drive e ativação
Antes de usar as referências PNG ausentes do Git, siga `references/README.md` para recuperar e verificar os arquivos canônicos. Ao concluir entregas, copie os artefatos e imagens para a estrutura existente do Google Drive do Agent Content, confirme a presença e registre URL e pendências. Nunca reporte cópia sem verificação. Preserve a privacidade e não publique automaticamente.
