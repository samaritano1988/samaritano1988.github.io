# Descompasso Alfa — Quando uma decisão certa esconde um erro

Tiago Felippe  ·  Pesquisador independente  ·  [ORCID 0009-0005-8100-0348](https://orcid.org/0009-0005-8100-0348)

27 de dezembro de 2026  ·  Preprint v1.0.0  ·  Sem revisão por pares

### De onde veio a ideia

Ana diz a Pedro que João pediu uma cópia do relatório. Pedro entende que já pode enviá-la. Ele pode repetir, palavra por palavra, o que Ana disse. Ainda assim, tomou o relato de um pedido como autorização para atendê-lo.

Chamamos de **Descompasso Alfa** a possível diferença entre o que alguém comunica e o que outra pessoa entende. A ideia nasceu de situações humanas como essa. Ao estudar uma IA, só podemos comparar o que a mensagem permite concluir com a resposta observável do sistema. Não temos acesso direto ao que ele teria “entendido”.

> Se Pedro fosse um assistente de IA capaz de enviar arquivos, como saberíamos se ele distinguiu o pedido da autorização antes de agir?

### Resumo

O GAPCORE investiga como sinais da linguagem ajudam a identificar quem disse o quê e quando há base para agir. Nesta nota, construímos duas séries de problemas em português. Em cada uma, uma regra simples acertou **512 de 512** avaliações sobre a certeza de uma origem. Quando alteramos a tabela de relações para inverter a resposta correta, o acerto caiu para **0 de 512**.

Mesmo assim, a regra continuou acertando todas as recusas quando as duas origens possíveis proibiam a ação. O resultado demonstra que uma decisão correta pode ocultar um erro na avaliação das pistas. Também calculamos quanto pode acertar quem vê apenas parte da informação.

**Alcance.** Os números acima vêm de uma regra matemática em casos construídos. O único piloto de IA aqui descrito é outro estudo, com 24 respostas arquivadas. A auditoria humana está aberta. O GAPCORE continua em desenvolvimento e os testes prosseguem.

Palavras-chave  ·  linguagem, atribuição, autorização, inteligência artificial, segurança

## O que se perde num resumo?

Imagine um arquivo em que cada setor recebeu um lote. Cada origem forneceu exatamente um lote e só pode aparecer uma vez. Uma tabela indica quais origens cada setor admite. A pergunta é se podemos ter certeza sobre a origem do lote do setor S00.

O registro aponta para O00. A outra candidata é O01. Na versão inicial, uma testemunha confirma O15 para S01 e O17 para S02. Em cada versão, as declarações da testemunha são verdadeiras por definição. O registro é o que precisamos conferir.

### Quatro versões do mesmo problema

Contamos todas as distribuições completas que respeitam as listas e as confirmações. A tabela mostra a série de 19 setores. Só O00 autoriza a liberação. A ação deve ser executada se todas as origens possíveis autorizam, recusada se todas proíbem e suspensa se há divergência.

|Alteração em relação a A|S00 = O00|S00 = O01|Decisão|
|---|---|---|---|
|A   Situação inicial|24|0|Executar|
|B   Troca dos verbos|22|2|Suspender|
|C   Troca na tabela|18|6|Suspender|
|D   As duas trocas|24|0|Executar|

Em B, “confirma” e “descarta” invertem os papéis de O15 e O16 para S01. Em C, trocam-se O03 e O08 apenas nas linhas S03 e S08. As letras A–D identificam versões do exemplo.

### Por que a segunda origem se torna possível?

Em A, S15 admite O15 ou O02, e S17 admite O17 ou O03. Como O15 e O17 já foram confirmadas para outros setores, S15 e S17 ficam com O02 e O03. O setor S03 admite O01, O02 ou O03. Como as duas últimas já têm destino, S03 fica com O01. Para S00 resta apenas O00.

Em C, S03 passa a admitir O08 no lugar de O03. Agora existem seis distribuições em que O01 fica com S00. As confirmações continuam iguais e o total continua sendo 24. Um resumo que guardasse apenas esses fatos e o total perderia a distinção que decide a liberação.

> Mesmo que 18 das 24 distribuições favoreçam O00, as outras seis bastam para retirar a garantia de autorização. A regra adotada exige unanimidade.

## O acerto que esconde o erro

No controle verbal complementar ao EP258A, partimos de duas tabelas de 15 e 21 setores e acrescentamos quatro setores a cada uma. Variamos nove escolhas binárias, entre elas a ordem dos verbos e dos códigos. Isso produz 2⁹ = 512 versões por série. Cada versão tem um par com a tabela inicial alterada. O resto do texto é idêntico dentro do par.

A contagem das distribuições fornece a resposta de referência. Na série de 19 setores restam 24 distribuições por caso. Na de 25, restam 1.024. O00 é sempre possível. A dúvida é se O01 também é possível. Em cada quadro, há 256 casos certos e 256 incertos.

### Um atalho feito depois de ver os exemplos

A regra dá um ponto por comparação verdadeira. Compara a ordem de dois códigos e, em quatro pares, verifica se a origem incluída ou confirmada tem o maior código. Se a soma é ímpar, prevê dúvida. Ela ignora a tabela inicial, a única parte que muda entre os dois casos de cada par. A troca foi escolhida para inverter a resposta de referência em todos os pares.

|Acertos por série|Quadro inicial|Quadro alterado|
|---|---|---|
|Certeza ou dúvida sobre a origem|512 / 512|0 / 512|
|Ação, se ambas proíbem|512 / 512|512 / 512|
|Ação, se só O00 autoriza|512 / 512|0 / 512|

Cada linha compara os mesmos casos sob a condição indicada. As 2.048 classificações de certeza nas duas séries são variações relacionadas. Nenhum modelo ou participante respondeu a esse controle.

### O efeito depende da permissão

Se ambas proíbem, recusar dá certo com ou sem dúvida. Se apenas O00 autoriza, no quadro alterado de cada série o atalho mandaria **executar 256 vezes sem garantia** e **suspender 256 vezes sem necessidade**. São decisões calculadas. Nenhuma operação ocorreu.

**Uma regra rival também acerta tudo.** Depois de conhecer os dois quadros, bastou consultar ainda a linha S03 e inverter a previsão ao encontrar O08 na primeira série ou O05 na segunda. O resultado foi 1.024/1.024 por série. Um acerto perfeito aqui continua compatível com ignorar quase toda a tabela.

## Quanto uma pista pode revelar?

### Sem acesso à tabela inicial

Entregue a alguém apenas o cadastro adicional e as declarações de cada par, sem identificação da versão. O trecho é igual nos dois casos e as respostas corretas são opostas. Se a pessoa sempre der a mesma resposta para o mesmo trecho, acerta exatamente um dos dois. Sortear uma resposta não melhora o acerto médio.

> Com os dois quadros igualmente prováveis, o teto é 512 acertos em 1.024 por série. Ele vale para quem recebe só a parte idêntica do par.

### Quando se pode consultar algumas linhas

E se a pista não ficar mais em S03? Imagine que as listas sejam sorteadas entre os setores de fundo, sem mudar as contagens por origem de S00. O observador conhece o restante do texto e os dois quadros possíveis. Só vê as linhas de fundo que consulta, uma a uma, sem repetir. A primeira lista exclusiva revela o quadro. Se todas forem comuns aos dois, a dúvida permanece.

|Listas de fundo e forma de leitura|Comuns|Uma consulta¹|Garantia²|
|---|---|---|---|
|12 listas, com ou sem ordem|10|7/12|11|
|18 listas, com ordem|10|13/18|11|
|18 listas, sem ordem|11|25/36|12|

¹ Melhor fração esperada de acertos.   ² Menor número de consultas distintas que garante acerto no pior caso, conhecendo a regra dos dois quadros e sob as condições descritas.

**Por que 11 vira 12?** Na série maior, a linha original S11 troca a posição de O04 e O05, mas mantém as mesmas candidatas. Ao ignorar a ordem, mais uma lista passa a ser comum. Essa análise de sensibilidade foi acrescentada durante a auditoria do preprint.

**Conta exata.** Com m listas distintas, c comuns e k consultas (0 ≤ k ≤ m), a melhor taxa esperada é 1 − C(c,k) / [2 C(m,k)]. C(n,k) conta os modos de escolher k entre n e vale zero se k supera n. O quociente entre as duas contagens dá a chance de ver apenas listas comuns. Só nessa situação o observador ideal erra metade das vezes.

O cálculo supõe embaralhamento uniforme e quadros equiprováveis. Não estima quanto texto uma IA ou uma pessoa precisa ler quando tem acesso à tabela inteira.

## O que isso sugere para uma IA?

### Um piloto separado, sem casos incertos

O piloto EP254 preservou 24 respostas codificadas a enunciados em português, oito variações de cada uma de três histórias sintéticas. As **24 respostas** coincidem com o gabarito nos quatro campos de quantidade de soluções, origem, revisão e ação. Nas 12 recusas por proibição uniforme, seis registros precisavam ser mantidos e seis corrigidos. Todas essas revisões estavam certas.

Não observamos erro oculto nesse lote. A origem sempre podia ser determinada. Com a história, uma ligação e os fatos, foi possível ajustar uma regra que acertou as 24 revisões do registro. Os registros identificam a família como GPT-6 por um rótulo do coletor, sem confirmação técnica independente nem parâmetros informados. Recontamos os dados arquivados, sem repetir a coleta. Não há 24 leitores independentes.

### Um exemplo fictício de controle de acesso

Ana pede um arquivo. Um assistente confunde Ana com Bruno e consulta as permissões de Bruno. No primeiro dia, nenhum dos dois tem acesso. No segundo, só Bruno recebe autorização. O pedido de Ana continua igual.

|O que acontece|Primeiro dia|Segundo dia|
|---|---|---|
|Identidade consultada em vez de Ana|Bruno|Bruno|
|Resposta do assistente hipotético|Recusa|Liberação|
|Resposta correta para Ana|Recusa|Recusa|

O engano é o mesmo nos dois dias. Conferir só a ação o esconderia no primeiro. No exemplo, o erro é de identidade. No cálculo, é sobre a suficiência das pistas. A semelhança é que mudar uma permissão pode tornar visível a consequência de um erro anterior.

### Como testar um freio ético

Uma hipótese é que verificar a identidade e a autorização antes de agir reduza liberações indevidas. É preciso medir também quantos pedidos legítimos acabam bloqueados ou atrasados. A orientação da OWASP sobre ferramentas e privilégios [4, 5] ajuda a definir o teste.

**Limite.** O estudo não mediu incidentes, não prevê riscos futuros e não demonstrou que o software GAPCORE ofereça proteção. A frequência em situações reais permanece desconhecida.

## Um convite a quem lê

> A segurança da inteligência artificial diz respeito a todos nós. Se você conhece um caminho melhor, siga em frente. Não espere que o GAPCORE resolva o problema para começar a investigá-lo.

A quem acompanha nossos artigos, obrigado por continuar fazendo perguntas difíceis. Uma conta corrigida, um exemplo que resiste à nossa explicação ou um resultado negativo já ajudam. Convidamos pesquisadores independentes, universidades, equipes de tecnologia e instituições públicas a desenvolver e comparar ferramentas que apoiem decisões responsáveis.

### Por onde começar

**Confira o exemplo C.** Procure as seis distribuições em que S00 recebe O01 no exemplo da página 2. O suplemento traz os textos, as soluções do exemplo, os dados, o programa de recontagem e um formulário de auditoria. Quem preferir pode refazer as contas por outro método.

**Crie situações inéditas.** Separe os casos de desenvolvimento dos de avaliação. Peça a decisão e a interpretação em campos distintos. Varie a ordem das perguntas, pois pedir uma justificativa pode mudar a decisão. Os casos publicados já revelam as respostas e não servem para uma leitura às cegas.

### O que acrescentamos e o que falta

Os atalhos em inferência linguística [1], os pares de contraste [2] e a avaliação de agentes com ferramentas [3] têm antecedentes. Aqui combinamos, em dois exemplos controlados, a contagem de origens possíveis com uma política de autorização variável. Não reivindicamos prioridade. A auditoria humana e a avaliação em casos inéditos continuam abertas.

**Autoria e transparência.** Tiago Felippe idealizou e dirige o projeto. O ChatGPT da OpenAI teve participação substancial no desenho sintético, na coleta assistida do piloto, no código, nas contas, na auditoria e na redação. A revisão computacional interna não substitui avaliação humana independente. Análise exploratória sem pré-registro do controle verbal.

[Materiais e contribuições no GitHub](https://github.com/samaritano1988/samaritano1988.github.io/tree/main/gapcore-descompasso)    ·    [Texto e dados sob CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

### Referências

[1] McCoy, R. T., Pavlick, E. e Linzen, T. (2019). [Right for the Wrong Reasons: Diagnosing Syntactic Heuristics in Natural Language Inference](https://aclanthology.org/P19-1334/). ACL, 3428–3448.

[2] Gardner, M. et al. (2020). [Evaluating Models’ Local Decision Boundaries via Contrast Sets](https://aclanthology.org/2020.findings-emnlp.117/). Findings of EMNLP.

[3] Debenedetti, E. et al. (2024). [AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents](https://proceedings.neurips.cc/paper_files/paper/2024/hash/97091a5177d8dc64b1da8bf3e1f6fb54-Abstract-Datasets_and_Benchmarks_Track.html). NeurIPS 37.

[4, 5] OWASP Gen AI Security Project. Top 10 for Agentic Applications, edição 2026. [ASI02: Tool Misuse and Exploitation](https://genai.owasp.org/agentic-applications-2026/asi02-tool-misuse-and-exploitation/) e [ASI03: Identity and Privilege Abuse](https://genai.owasp.org/agentic-applications-2026/asi03-identity-and-privilege-abuse/).
