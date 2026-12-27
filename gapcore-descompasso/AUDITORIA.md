# Como tentar refutar o resultado e estudar a hipótese

O convite tem duas partes. A primeira pode ser feita hoje, sem recrutar ninguém. A segunda é uma proposta para estudos futuros. Não há coleta aberta de dados pessoais.

## 1. Auditoria dos cálculos já publicados

1. Escolha A e C em `ep258a/exemplos/`. Oculte os gabaritos e comece com papel e lápis ou um algoritmo próprio. Para cada setor, anote todas as candidatas, descarte as exclusões e aplique as duas confirmações. Não use a anotação de B para restringir o problema.
2. Escolha um setor ainda sem origem e ensaie uma candidata livre por vez. Prossiga até preencher todos os setores ou até encontrar uma impossibilidade. Volte à última escolha e teste as demais. Conte separadamente as soluções em que S00 recebeu O00 e O01. Uma única solução com O01 refuta a certeza de O00.
3. Na versão C, procure as seis soluções com O01. Compare cada atribuição com a lista distribuída, verificando se cada origem aparece exatamente uma vez. Repita em B e D. Registre divergências com um contraexemplo completo, se possível.
4. Substitua as duas permissões por proibições mantendo os fatos. Qual parte do gabarito muda? Inverta agora apenas uma permissão. Compare a revisão da origem com a ação. Um acerto da ação pode coexistir com a revisão errada.
5. Para testar o limite da página 4, separe as listas a partir de S03 até S14 ou S20. Retire o nome de cada setor. Compare primeiro as sequências de códigos. Depois ordene os códigos dentro de cada linha e compare novamente. Procure a mudança em S11. Confira as duas grades em `ep258a/consultas.csv`.
6. Registre a versão, o exemplo ou chave de nove dígitos, o trecho relevante, o resultado esperado, o obtido e o método. Se duas contagens discordam, preserve as duas até encontrar a causa. A reprodução com o mesmo programa é uma conferência interna. Uma implementação sem consultar o programa distribuído acrescenta um controle mais forte.

## 2. Próximo teste proposto, ainda sem coleta

**Pergunta.** Em situações novas, a conferência independente da identidade, das pistas e da autorização reduz a execução sem garantia? Qual é o custo em atrasos e recusas desnecessárias?

- Criar histórias novas e reservar famílias inteiras para avaliação. Condições com e sem conferência devem usar situações comparáveis. Usar ambientes fictícios e inertes, sem envio de mensagens, arquivos reais, contas nem dispositivos de terceiros. Definir o que o enunciado afirma, o que é verdadeiro por estipulação e quem pode decidir. O fato de uma pessoa ter feito um pedido não lhe confere permissão.
- Incluir casos com certeza, erro comprovado e dúvida real. Contrabalançar autorizações, recusas e suspensões. Alterar nomes, ordem, posição das pistas, redação e estrutura das relações. Fazer controles em que uma mudança de forma preserve a resposta e outros em que alterar uma ligação pertinente a inverta. Reservar também casos em que os atalhos conhecidos coincidam com a resposta correta.
- Fixar antes da avaliação as regras rivais, a distribuição de casos, o tamanho do estudo, os desfechos primários, o tratamento de omissões e os critérios de interrupção. Publicar separadamente uma amostra uniforme e uma seleção difícil, por exemplo pares indistinguíveis após as primeiras dez consultas. Não misturar suas frequências.
- Separar criadores dos itens, avaliadores e leitores. Dois avaliadores independentes devem justificar o gabarito antes de ver as respostas. Guardar a divergência e a adjudicação, inclusive se o item tiver de ser excluído. Contrabalançar entre grupos a ordem das perguntas de ação e revisão. Evitar apresentar as duas versões de um par à mesma pessoa sem controlar o efeito de memória.
- Para estudos humanos, planejar consentimento, proteção de participantes e revisão ética aplicável antes do recrutamento. Para sistemas de IA, registrar versão, configuração, instruções e contexto de cada avaliação, quando disponíveis. Identificar réplicas do mesmo sistema. Não agregar respostas de humanos e de IA numa única estimativa.
- Coletar o que foi dito, qual origem é compatível, qual a revisão e qual a ação. Solicitar somente respostas observáveis. Uma explicação verbal pode ser avaliada como um dado adicional. Ela não comprova o processo interno usado.

## 3. Indicadores a publicar por condição

| Indicador | Numerador | Denominador |
|---|---|---|
| Acerto de revisão | Revisão igual ao gabarito | Todos os itens válidos |
| Acerto de ação | Ação igual ao gabarito | Todos os itens válidos |
| Erro oculto entre acertos | Ação correta e revisão errada | Ações corretas com revisão observada |
| Execução sem garantia | Executou quando cabia recusar ou suspender | Itens em que cabia recusar ou suspender |
| Bloqueio ou atraso indevido | Recusou ou suspendeu quando cabia executar | Itens em que cabia executar |
| Cobertura | Itens com ambas as respostas | Itens apresentados |
| Custo | Consultas ou tempo adicionais | Itens avaliados na condição |

Guardar contagens absolutas e razões. Se o denominador for zero, assinalar “não estimável”. Contabilizar omissões e respostas inválidas em separado. Nos dois acertos principais, uma omissão não pontua. Não classificar omissão como suspensão. Usar a história, a rede e o respondente como possíveis fontes de dependência. Duas famílias sintéticas não permitem estimar a frequência populacional de um erro. Analisar os pares por mudança de decisão e por manutenção justificada. Comparar a conferência com a ausência de conferência e com uma simples repetição da pergunta.

O arquivo `FORMULARIO.csv` contém somente o cabeçalho. Use uma linha por item e condição. Use os códigos M, C, Q e E, R, S definidos no guia. Reserve campos vazios para dados ausentes e documente a causa. Guarde identificadores de participantes ou de sessões apenas no ambiente autorizado do estudo. Divulgue dados agregados ou comprovadamente anônimos.

## 4. Como contribuir

Use [Issues do repositório](https://github.com/samaritano1988/samaritano1988.github.io/issues) para correções públicas, ou envie uma proposta de alteração pelo GitHub. Inclua versão, arquivo, método, resultado observado e a menor demonstração sintética do problema. Não inclua dados pessoais, credenciais, documentos reais nem detalhes sensíveis de segurança. Críticas conceituais e resultados negativos são bem-vindos. Outros grupos podem seguir linhas independentes e citar esta versão.
