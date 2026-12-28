# GAPCORE — Descompasso Alfa DA10–DA39. O que a resposta final esconde

**Tiago Felippe** · [ORCID](https://orcid.org/0009-0005-8100-0348) · 28 de dezembro de 2026 · Nota técnica v1.0 · Português

[DOI 10.5281/zenodo.25730114](https://doi.org/10.5281/zenodo.25730114) · [Zenodo](https://zenodo.org/records/25730114) · [Nota em PDF](GAPCORE_Descompasso_Alfa_DA10-39_v1.pdf) · [Suplemento em ZIP](GAPCORE_Descompasso_Alfa_DA10-39_Suplemento_v1.zip) · [Citação BibTeX](CITACAO.bib) · [SHA-256](SHA256SUMS)

Em uma comparação do GAPCORE, 160 de 572 entradas mudaram de percurso e todas conservaram a decisão final. Na reanálise de respostas de IA, o gabarito reproduziu a contagem de 120 em 160 pares. A proporção descreve a tarefa e não mede a taxa de erro dos modelos.

## O que os dados permitem concluir

- **Software.** Na comparação 3562A, os dois grupos preservaram as contagens por folha. Entre as 72 entradas que mudaram a resposta na pergunta estudada, oito ficaram sem percurso inverso.
- **Respostas arquivadas.** Para cada um dos nove identificadores de modelo, 120 dos 160 pares de itens diferentes com a mesma conclusão apresentaram uma diferença parcial. Não houve divergência entre identificadores no mesmo item.
- **Simulação.** Com dois critérios para escolher um arquivo e esclarecimento perfeito, perguntar só quando os critérios divergiam reduziu as perguntas de 72 para 48 sem erros. A eficácia em agentes reais permanece em aberto.

## Reprodução

Baixe a nota e o suplemento para a mesma pasta. Em um sistema com GNU coreutils, salve também o arquivo SHA256SUMS e execute `sha256sum -c SHA256SUMS`. Extraia o ZIP em uma pasta vazia, entre nela e use Python 3.11 ou 3.12 com SQLite.

```bash
python3 -I -B reproduzir.py
python3 -I -B controle.py
```

O primeiro programa verifica os 18 arquivos do manifesto interno e compara os resultados com `resultados.json`. O segundo refaz as contagens por SQL. O resultado esperado é 160 e 120 por identificador e no gabarito, com zero conflitos no mesmo item. Para processamento automático, leia `agentes.json` e preserve inteiros de precisão arbitrária.

A reprodução cobre os cruzamentos desta síntese e os exemplos selecionados. As buscas de otimização das trinta etapas não estão integralmente incluídas. Consulte também a [DA9](../da9/) e o [estudo Signos](https://doi.org/10.5281/zenodo.25534959).

## Autoria e licenças

Tiago Felippe idealizou e supervisionou o trabalho. O ChatGPT da OpenAI prestou assistência substancial no desenho, na programação, na análise, na conferência e na redação. Verificação interna, sem revisão externa.

© 2026 Tiago Felippe. Texto, documentação e dados sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Código sob [MIT](https://opensource.org/license/mit), com aviso em `MIT.txt` no suplemento.
