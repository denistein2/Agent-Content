# Como testar o visual dos cards internos

**Pergunta de decisão** — Vale repetir o formato de fotos naturais em outra rodada do Agent Content? A variável é a linguagem visual dos cards 2 a 10. Com a mesma foto na capa das duas versões, este teste não avalia a melhor capa, a frequência ideal, o algoritmo da plataforma nem o efeito de trocar de conta.

## Antes de começar

1. Copie [plano.csv](plano.csv) para fora do repositório. Ele já contém 14 pautas e 28 posições em rascunho. O dia 1 é relativo. Os horários de Brasília, 12h30 e 19h30, são propostas para dividir a exposição, sem evidência de superioridade. Nenhum horário reserva publicação.
2. Defina uma conta do Instagram, público de prestadores de serviço, objetivo, oferta, fonte de medição e responsável por guardar evidências. Registre em privado a versão de cada par, a data inicial, a autorização e o que conta como lead e conversão. Cada par tem uma chamada específica. O exemplo [P01](exemplos.md) mostra a profundidade esperada para as demais pautas.
3. Só avance após o fim explícito da pausa, aprovação editorial, confirmação dos direitos e autorização por peça. Preserve espaço para atender as conversas. Se houver sobreposição com outro teste, capacidade insuficiente, problema de privacidade ou retirada de autorização, interrompa e registre o motivo. Não complete o volume a qualquer custo.

## Por que os pares se repetem

Cada dia tem um ilustrado e uma foto em horários distintos. Um tema que entra no primeiro dia às 12h30 volta no oitavo às 12h30 com o outro formato. Sete temas começam com foto e sete com ilustração. A alternância equilibra os horários no total. Mantenha a mesma capa, dez cards, texto, legenda, chamada, conta e distribuição orgânica dentro do par. Em ambos, identifique mídia sintética quando aplicável.

O público pode reconhecer a repetição. Se o segundo post de cada tema perder força, a ordem pode explicar o resultado. Registre também feriados, tópicos em alta e mudanças externas. Isto é um piloto observacional. Pessoas alcançadas podem se repetir entre posts. Uma diferença de taxa não comprova causalidade. Evite distribuir as adaptações de Threads durante a janela dos pares.

## Preenchimento na cópia privada

Mantenha UTF-8, vírgulas e o cabeçalho. Não apague linhas. Guarde separadamente evidências, referência do post, horário real, momento da leitura e justificativas. Não coloque identificadores pessoais no CSV.

| Campo | Como preencher |
|---|---|
| par, dia, hora, formato | Preserve a alocação original. A ordem das linhas é livre. |
| gancho, palavra, acao | São orientações de pauta. Antes do início, qualquer ajuste deve valer para os dois membros do par. |
| estado | Use rascunho para peça não lançada, pendente para janela aberta, 72h para leitura encerrada e excluido para desvio documentado. |
| alcance, salvamentos | Contas alcançadas e salvamentos do post na mesma janela, respectivamente. Nunca use impressões ou visualizações no lugar de alcance. |
| compartilhamentos, visitas | Use compartilhamentos e visitas ao perfil atribuíveis ao post. |
| leads, conversoes | Conte oportunidades qualificadas e fechamentos atribuíveis à peça dentro da janela. Elimine duplicatas na base privada. Não atribua pelo total da conta ou só pela palavra-chave. |

Leia os resultados 72 horas após cada publicação. Os acompanhamentos de rotina em 1h, 24h, 48h e 7 dias continuam separados. Se só houver o total acumulado de outra idade, deixe o campo vazio. Preencha contagens inteiras não negativas apenas em linhas 72h. Zero é uma medição explícita. Ausência fica em branco. Desvio de horário, mídia paga, mudança de texto ou problema de atribuição primária invalida a comparação. Marque a linha como excluido e preserve a evidência em separado. Não exclua um post só por desempenho baixo.

## Rodar e interpretar

Na raiz do projeto, valide a cópia original com Python 3.10 ou posterior, sem rede nem dependências adicionais.

```sh
python3 -I scripts/distribuicao_organica.py .agents/skills/distribuicao-organica/references/plano.csv
python3 -I -B -m unittest discover -s tests/organic -v
```

Para analisar a rodada, use o caminho do CSV privado como argumento. O script valida a estrutura declarada, sem conferir a autenticidade dos horários ou capturas. Sai com código 2 para erro de entrada. Um plano sem métricas é aceito e retorna SEM_DADOS.

- Cada taxa equivale a 1.000 × salvamentos / alcance. A diferença é a taxa da foto menos a do ilustrado, no mesmo par. A mediana dá o mesmo peso a cada tema. Valores positivos favorecem a foto. A decisão usa as frações antes do arredondamento.
- O par sai do cálculo se qualquer peça não estiver em 72h, faltar alcance ou salvamentos ou houver alcance zero. A saída indica o primeiro impedimento por par. Cada métrica secundária usa só os pares válidos que também têm os dois valores daquela métrica. O relatório exibe a quantidade e a mediana das diferenças por mil.
- **AGUARDAR** enquanto restar rascunho ou janela aberta após o início. Não encerre por resultado favorável. Com duas semanas completas, a última leitura ocorre no dia 17.
- **RETESTAR_FOTO** ou **RETESTAR_ILUSTRADO** exige pelo menos cinco pares válidos em cada ordem, mediana favorável nas duas ordens e vantagem em pelo menos dois terços de todos os pares válidos. Empates entram no denominador. São critérios operacionais propostos para decidir se vale repetir, sem pretensão de significância estatística.
- **INCONCLUSIVO** nos demais casos encerrados. Registre lacunas ou divergências. Antes de propor nova rodada, compare o esforço de produção e as conversas qualificadas. Mais salvamentos com menos leads exige investigação comercial. Nenhuma saída permite escalar, publicar ou contatar pessoas automaticamente.
