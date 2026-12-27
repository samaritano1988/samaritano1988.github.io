# Duas verificações matemáticas

## Por que até as contagens aos pares podem ser insuficientes

Defina T como a presença de O00 em S00, F como a confirmação sobre S01 e G como a confirmação sobre S02. Primeiro conte distribuições que respeitem as listas, antes de exigir F e G. As colunas abaixo são contagens de eventos. Na tabela de dados `ep258a/margens.csv`, F e G são os eventos denominados A e B em `par`. Nos cabeçalhos das células, F e V significam falso e verdadeiro.

| Setores | Total | T | F | G | T e F | T e G | F e G | T, F e G observados |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| 19 | 576 | 552 | 96 | 144 | 90 | 138 | 24 | 18, 22 ou 24 |
| 25 | 33.280 | 30.720 | 5.888 | 5.888 | 5.376 | 5.376 | 1.024 | 512, 896 ou 1.024 |

Na primeira série há 96 − 90 = 6 distribuições com F e sem T, e 144 − 138 = 6 com G e sem T. As que satisfazem as duas confirmações e contrariam T estão nos dois grupos. São no máximo seis. Entre as 24 que satisfazem F e G, pelo menos 18 e no máximo 24 satisfazem T. As versões A e C atingem os dois extremos. Na segunda série, o mesmo raciocínio dá 1.024 − 512 = 512 como limite inferior e 1.024 como superior. Os dois extremos ocorrem. As margens aos pares permanecem iguais em cada série, ainda que mude o total triplo. A conta não pressupõe independência dos fatos.

Cada versão descreve um problema diferente. As confirmações são verdadeiras nas distribuições retidas de cada problema. A troca da tabela modifica a informação disponível. Um resumo que guarda apenas as margens perde uma relação relevante. Isso não implica que mensagens verdadeiras sempre percam informação.

## Limite de acesso às listas

Após fixar os demais elementos, o observador conhece as duas coleções de m listas distintas e sabe que as duas versões têm respostas opostas e chances iguais. Ele recebe as listas de fundo apenas sob consulta, após uma permutação uniforme dos setores de fundo, sem ver previamente os conteúdos nem a posição de uma pista. Esses setores não são citados pelos fatos ou pelo pedido. Permutar as linhas apenas renomeia esses setores, preservando as contagens no alvo.

Se c listas são comuns e k linhas distintas são consultadas, há C(m,k) subconjuntos possíveis em cada quadro. Em C(c,k) deles, todas as listas são comuns. Qualquer sequência só com listas comuns tem a mesma probabilidade sob ambos os quadros. Adaptar a próxima posição às respostas anteriores não distingue as posições ainda não consultadas, pois continuam permutadas uniformemente. Quando aparece uma lista exclusiva, o quadro fica determinado. Logo o melhor acerto esperado é

**A(k) = 1 − C(c,k) / [2 C(m,k)]**, para 0 ≤ k ≤ m e C(c,k) = 0 se k > c.

O máximo é atingível por quem usa a primeira pista exclusiva e, na falta dela, escolhe um quadro. Identificar o quadro permite determinar a resposta porque o restante do problema e a correspondência entre quadros e rótulos são conhecidos. Se a tabela toda estiver disponível para leitura prévia ou se os pares tiverem pesos diferentes, essa derivação não serve sem ajustes.

O controle histórico preservou a ordem das candidatas. Ao recalcular esta versão para listas entendidas como conjuntos, a linha S11 na série de 25 setores deixa de distinguir os quadros. A quantidade de listas comuns passa de 10 a 11. Com 11 consultas a taxa máxima ainda é 63.647/63.648 nesse regime. Com 12 é 1. O efeito de uma simples permutação interna demonstra a dependência do resultado em relação à representação escolhida. O arquivo `ep258a/consultas.csv` apresenta ambos os regimes e o verificador enumera os subconjuntos.

## O que o resultado não identifica

A classificação relevante neste controle é a possibilidade de determinar uma origem. Confundi-la com uma troca efetiva de identidade ampliaria indevidamente a conclusão. Tampouco há evidência de que uma IA use a regra desenhada aqui. O acerto de uma política pode ser insensível à classificação. Por exemplo, a proibição uniforme devolve R tanto para certeza como para incerteza. Procurar os dois erros separadamente é a hipótese metodológica a investigar.
