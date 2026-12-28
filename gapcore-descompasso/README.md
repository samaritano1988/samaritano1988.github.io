# Descompasso Alfa — Quando uma decisão certa esconde um erro

**Tiago Felippe** · [ORCID](https://orcid.org/0009-0005-8100-0348) · 27 de dezembro de 2026 · Preprint v1.0.0 · Português

Ana relata que João pediu um relatório. Pedro entende que pode enviá-lo. Como avaliar o que Pedro inferiu se olhamos apenas para a ação final?

[Zenodo](https://zenodo.org/records/25672829) · [DOI 10.5281/zenodo.25672829](https://doi.org/10.5281/zenodo.25672829) · [Preprint em PDF](GAPCORE_Descompasso_Alfa_v1.0.0.pdf) · [Ler no GitHub](PREPRINT.md) · [Dados e código em ZIP](GAPCORE_Descompasso_Alfa_Suplemento_v1.0.0.zip) · [Citação BibTeX](CITACAO.bib)

## Outros trabalhos da série

[Descompasso Alfa DA10–DA39 — O que a resposta final esconde](da10-39/) · Síntese técnica v1.0 · [DOI 10.5281/zenodo.25730114](https://doi.org/10.5281/zenodo.25730114).

[Descompasso Alfa DA9 — Dois erros possíveis e o custo de decidir com dez perguntas](da9/) · Nota técnica v1.0 · [DOI 10.5281/zenodo.25693326](https://doi.org/10.5281/zenodo.25693326). A DA9 tem arquivos e citação próprios.

## Escopo

Por série, uma regra feita conhecendo os exemplos acertou 512 de 512 avaliações de certeza e depois errou as 512 quando a tabela foi alterada para inverter as respostas. Sob proibição uniforme, todas as recusas continuaram corretas. Essa construção mede uma propriedade da regra. O piloto separado EP254 tem 24 respostas arquivadas, todas corretas, sem casos incertos. Não há demonstração de eficácia do software GAPCORE nem estimativa de risco real.

## Como auditar e contribuir

1. Extraia o ZIP. Leia o README e o guia de recontagem. Para conferir as 96 soluções dos exemplos, consulte `ep258a/exemplos/atribuicoes.csv`.
2. Inspecione [recontar.py](recontar.py). No diretório extraído, execute `python3 -I -B recontar.py` usando Python 3.12. O programa usa os dados do ZIP. Não precisa de internet ou de um serviço de IA.
3. Veja [a nota técnica](NOTA_TECNICA.md), o [protocolo de auditoria](AUDITORIA.md) e o [formulário vazio](FORMULARIO.csv). Relate correções em [Issues](https://github.com/samaritano1988/samaritano1988.github.io/issues) com a versão e um exemplo sintético. Evite dados pessoais ou sensíveis.
4. Confira as somas [SHA-256](SHA256SUMS). O suplemento contém um segundo manifesto para os arquivos internos.

O ChatGPT da OpenAI teve participação substancial no desenho, nas leituras simuladas do piloto, no código, na análise, na auditoria e na redação. A revisão humana independente está aberta. Texto e dados sob [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## English summary

**Alpha Mismatch — When a correct decision hides an error.** Two synthetic problem families separate certainty about a source from permission to act. A hand-crafted rule fails every certainty judgment after a deliberate contrast, while all refusals remain correct under uniform prohibition. This is a mathematical construction. A separate pilot contains 24 archived responses and no uncertain cases. The preprint has not undergone peer review. Independent audits, counterexamples and negative results are welcome.
