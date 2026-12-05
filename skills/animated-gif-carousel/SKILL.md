---
name: animated-gif-carousel
description: Planeja, gera e valida carrosséis com GIFs independentes e movimento interno de elementos; exporta MP4 para publicação humana em redes sociais.
---

# Animated GIF Carousel — v1

## Gatilho e contrato
Use quando houver pedido de carrossel animado, GIF, card com movimento interno ou adaptação de conteúdo para Threads/Instagram. Não use para simples slideshow. Leia README e instruções editoriais aplicáveis antes de executar. Se a geração de imagem/edição não estiver disponível, entregue storyboard e marque BLOCKED, nunca simule render.

## Entrada
- Tema, audiência, objetivo, canal, CTA e assinatura autorizada.
- Referências visuais, fontes factuais e restrições de identidade.
- Quantidade de cards (padrão 4), formato (padrão 4:5, alvo 1080×1350), duração por loop (padrão 3–5 s), movimentos por elemento, idioma.
- Não inventar métricas, logotipos oficiais, telas reais, dados privados ou resultados. Mockups precisam ser rotulados como ilustrativos quando possam ser confundidos com produto real.

## Pipeline
1. Radar: verificar afirmações sobre produto e fontes; separar fatos de hipóteses.
2. Copy: card 1 gancho; 2 conceito; 3 aplicação; 4 CTA. Uma ideia por card; texto curto, revisão ortográfica PT-BR.
3. Direção: fixar paleta, fontes, mascot/elementos, enquadramento e assinatura; aprovar primeiro frame como referência visual. Escrever manifesto por card com copy exata, objetos animados, áreas estáticas e movimento.
4. Render: preferir animação por camadas (SVG/CSS/Remotion ou ferramenta equivalente) para manter tipografia e fundo imóveis; alternativa image-to-video ou spritesheet 3×3, 9 células iguais, sem separadores, margem ou numeração; uma folha por card. Não entregar spritesheet como GIF. Para spritesheets, manter texto, posição e composição rigorosamente iguais; animar olhos, mãos, LEDs, órbita, gráficos ou cursor. Não animar o slide inteiro.
5. Montagem: usar scripts/assemble.py para converter uma folha validada em GIF e MP4. Para motion por camadas, exportar diretamente os dois formatos. Manter loop contínuo, sem flash, cortes abruptos ou frames duplicados em excesso. Se possível 12–24 fps na animação; MP4 30 fps compatível. Não confundir upscale com alta definição nativa.
6. QA: abrir e reproduzir cada GIF/MP4; conferir quantidade, proporção, resolução, movimento real, texto estável, continuidade, legibilidade móvel, cortes, consistência entre cards, ordem e CTA. Reprovar se qualquer card faltar, houver drift visual evidente ou texto incorreto. Revisão humana obrigatória antes de publicar; sem publicação automática.
7. Empacotar: uma pasta por dia e campanha, arquivos numerados 01–04, GIF e MP4 por card, poster PNG opcional, roteiro.md, legenda.md, manifest.json e qa.md; ZIP baixável. Verificar se arquivos existem e abrem; não prometer download de arquivo não criado.
8. Publicação humana: verificar requisitos atuais da plataforma; usar MP4 independente por card quando GIF não for suportado no upload/carrossel. Não confundir GIF animado com suporte nativo a upload GIF. Após aprovação registrar link real, data, métricas observadas e aprendizados; não atribuir causalidade sem teste.

## Exemplo — Muse Spaces (ilustrativo)
01: "E se tu pudesse criar teu próprio app conversando com uma IA?" Mascote digita; LED pulsa.
02: "Conheça o Muse Spaces." Cards flutuam, esfera orbita.
03: "Organize projetos, estudos, finanças e conteúdo." Barras crescem, checklist marca, calendário pulsa.
04: "Qual Space tu criaria primeiro?" Cursor e balão de comentário pulsam.
Manter a mesma identidade nos quatro cards; verificar capacidades do produto em fontes confiáveis antes de usar as afirmações.

## Gates
- G0 FACTS: fonte e copy.
- G1 DESIGN: referência e manifesto por card.
- G2 ARTIFACT: GIF e MP4 reais, playback confirmado.
- G3 QUALITY: todos os cards consistentes, texto estável e animação interna.
- G4 HUMAN: aprovação editorial explícita; publicar somente por ação humana.
Status: PASS, FAIL, BLOCKED, NOT_VERIFIED. Sem evidência, não declarar PASS.

## Handoff
Registrar fatos, decisões, hipóteses, arquivos, comandos, resultados de QA, falhas, limitações e próximo passo. Não incluir credenciais, leads ou informações pessoais no repositório público.
