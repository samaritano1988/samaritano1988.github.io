# GAPCORE — Descompasso Alfa DA9. Dois erros possíveis e o custo de decidir com dez perguntas

**Tiago Felippe** · [ORCID](https://orcid.org/0009-0005-8100-0348) · 27 de dezembro de 2026 · Nota técnica v1.0 · Português

[Zenodo](https://zenodo.org/records/25693326) · [DOI 10.5281/zenodo.25693326](https://doi.org/10.5281/zenodo.25693326) · [Nota em PDF](GAPCORE_DA9_Nota_Tecnica_20261227_v1.pdf) · [Suplemento em ZIP](GAPCORE_DA9_Suplemento_20261227_v1.zip) · [BibTeX](CITACAO.bib) · [SHA-256](SHA256SUMS)

## O que muda quando trocamos uma pergunta?

Quatro relatos vêm de três fontes. Uma delas aparece duas vezes e no máximo uma pode errar. O sistema tem dez perguntas e só pode decidir se tiver certeza. O estudo compara duas listas de mensagens que diferem em um bit. Há 21.006 observações decidíveis por par de regras de erro e outras 72 que obrigam o sistema a se abster.

| Regras de erro permitidas | Abstenções evitáveis em A | Abstenções evitáveis em B |
| --- | ---: | ---: |
| YW | 14 | 14 |
| YZ | 16 | 28 |
| WZ | 14 | 14 |

Apenas em YZ a lista B exige mais abstenções evitáveis. A diferença é de 0,0571 ponto percentual. Permitir uma leitura condicional no máximo uma vez por caminho, dentro das dez perguntas, reduz o mínimo de B para 16 e mantém o de A em 16. A página 4 define a leitura. A página 5 acompanha uma decisão até a oitava pergunta.

## Como conferir

Os dois arquivos são cópias exatas dos publicados no Zenodo. Na pasta com o PDF, o ZIP e o manifesto, execute em Bash com GNU coreutils, unzip, diff e Python 3.10 ou superior.

```bash
sha256sum -c SHA256SUMS
unzip GAPCORE_DA9_Suplemento_20261227_v1.zip -d verificacao
cd verificacao/DA9
bash reproduzir.sh conferir
```

O modo `conferir` reconstrói os casos, verifica as árvores e compara as tabelas usando os limites arquivados. Para refazer também as otimizações, use `bash reproduzir.sh total` com g++ e suporte a C++17. Consulte `LEIAME.md` e `METODO.md` dentro do ZIP. Os resultados principais estão em `tabelas/contrastes.csv`, `tabelas/cotas.csv` e `tabelas/acesso.csv`.

O resultado vale para o modelo sintético. Não mede o desempenho de pessoas ou sistemas reais. O ChatGPT da OpenAI teve participação substancial no desenho dos testes, na programação, nos cálculos, na análise e na redação. As verificações foram internas. Para comunicar uma divergência, indique a versão, o comando e a saída obtida em [Issues](https://github.com/samaritano1988/samaritano1988.github.io/issues).

## Citação e licenças

Felippe, T. (2026). *GAPCORE — Descompasso Alfa DA9. Dois erros possíveis e o custo de decidir com dez perguntas* (versão 1.0). Zenodo. https://doi.org/10.5281/zenodo.25693326

© 2026 Tiago Felippe. Texto, documentação e dados sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Código do suplemento sob [MIT](https://opensource.org/license/mit).

## English summary

**Alpha Mismatch DA9 — Two possible errors and the cost of deciding with ten questions.** Four reports come from three sources, at most one of which can be wrong. Only one of the three tested pairs of error rules produced a disadvantage for list B. Across 21,006 decidable cases for the YZ pair, a conditional query reduced avoidable abstentions for list B from 28 to 16. The limit remained ten questions. List A stayed at 16. These findings are confined to the synthetic model. Verification was internal. The report and the reproduction guide are in Portuguese.
