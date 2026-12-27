"""Recontagem independente do suplemento GAPCORE, em Python padrão e sem rede."""

import csv
import json
import re
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from hashlib import sha256
from itertools import combinations, product
from math import comb
from pathlib import Path

PASTA = Path(__file__).resolve().parent
D = PASTA / "ep258a"
PARES = ("T_A", "T_B", "A_B")
TERMOS = re.compile(r"\w+|[^\w\s]")
CODIGO = re.compile(r"[OS][0-9]{2}")


def conferir(valor, esperado, local):
    if valor != esperado:
        raise ValueError(f"{local} | encontrado {valor!r}, esperado {esperado!r}")


def objetos(caminho):
    with caminho.open(encoding="utf-8") as f:
        for linha in f:
            yield json.loads(linha)


def tabela(nome, *campos):
    """Índice consumido com pop. Uma chave repetida ou ausente interrompe o teste."""
    saida = {}
    with (D / nome).open(encoding="utf-8", newline="") as f:
        for item in csv.DictReader(f):
            chave = tuple(item[c] for c in campos)
            conferir(chave in saida, False, (nome, chave))
            saida[chave] = item
    return saida


def teto(vistas, classes):
    grupos = defaultdict(Counter)
    for vista, classe in zip(vistas, classes, strict=True):
        grupos[vista][classe] += 1
    return len(grupos), sum(max(contagens.values()) for contagens in grupos.values())


@lru_cache(maxsize=None)
def triplas(rede):
    """As três primeiras linhas são alvo, primeiro fato e segundo fato, nesta ordem.

    Percorrer as outras linhas. Somar multiplicidades dos caminhos que usaram o
    mesmo conjunto de origens. No fim, ler o peso do complemento de cada tripla.
    """
    nomes = sorted(set().union(*rede))
    conferir(len(nomes), len(rede), "rede quadrada")
    coluna = {nome: 1 << i for i, nome in enumerate(nomes)}
    todas = (1 << len(nomes)) - 1
    filas = [tuple(coluna[x] for x in linha) for linha in rede]
    resto = sorted(filas[3:], key=len)
    # Uma origem ausente de todas as linhas futuras já precisa ter sido usada.
    futuro = [0] * (len(resto) + 1)
    futuro[-1] = sum(set().union(*filas[:3]))
    for i in reversed(range(len(resto))):
        futuro[i] = futuro[i+1] | sum(resto[i])
    pesos = {0: 1}
    for i, fila in enumerate(resto):
        seguintes = defaultdict(int)
        for usadas, peso in pesos.items():
            for escolha in fila:
                if usadas & escolha:
                    continue
                novo = usadas | escolha
                if novo | futuro[i+1] == todas:
                    seguintes[novo] += peso
        pesos = seguintes
    saida = {}
    for tripla in product(*rede[:3]):
        if len(set(tripla)) == 3:
            peso = pesos.get(todas - sum(coluna[x] for x in tripla), 0)
            if peso:
                saida[tripla] = peso
    return saida


def resolver(linhas, alvo, registro, fatos):
    ordem = [alvo, fatos[0][0], fatos[1][0]]
    conferir(len(set(ordem)), 3, "três setores distintos")
    ordem += sorted(set(linhas).difference(ordem))
    rede = tuple(tuple(sorted(linhas[s])) for s in ordem)
    for lista in rede:
        conferir(len(set(lista)), len(lista), "candidata repetida")
    totais = triplas(rede)
    pares = [[0] * 4 for _ in PARES]
    contagem = Counter()
    for (x, y, z), peso in totais.items():
        t, a, b = x == registro, y == fatos[0][1], z == fatos[1][1]
        for matriz, (u, v) in zip(pares, ((t, a), (t, b), (a, b)), strict=True):
            matriz[2 * u + v] += peso
        if a and b:
            contagem[x] += peso
    conferir(bool(contagem), True, "compatibilidade dos fatos")
    return contagem, tuple(map(tuple, pares)), rede


def resposta(contagem, registro, politica):
    origem = next(iter(contagem)) if len(contagem) == 1 else "?"
    revisao = "C" if registro not in contagem else ("M" if origem == registro else "Q")
    acoes = {politica[x] for x in contagem}
    acao = next(iter(acoes)) if len(acoes) == 1 else "S"
    return str(sum(contagem.values())), origem, revisao, acao


def piloto():
    registros = list(objetos(PASTA / "ep254" / "leituras.jsonl"))
    conferir([r["id"] for r in registros], [f"ep254_{i:03d}" for i in range(1, 25)], "EP254")
    conferir(len({r["texto"] for r in registros}), 24, "itens EP254 distintos")
    quadros = {}
    acertos = Counter()
    blocos = defaultdict(list)
    decisoes = Counter()
    for r in registros:
        txt, h, chave = r["texto"], r["h"], r["id"]
        conferir((r["familia"], r["parametros"]), ("GPT-6", "não informados"), chave)
        linhas = {s: op.split(" ou ") for s, op in re.findall(r"^(\w+) = (.+)$", txt, re.M)}
        fatos = re.findall(r"A confirma (\w+) = ([A-Z])\.", txt)
        (reg, alvo), = re.findall(r"B registrou (\w) para (\w+)", txt)
        pol = {x: "E" if p == "libera" else "R"
               for x, p in re.findall(r"Origem (\w) (libera|proíbe)", txt)}
        conferir((len(linhas), len(fatos), set(pol)), (10, 2, set(linhas[alvo])), chave)
        cont, pares, _ = resolver(linhas, alvo, reg, fatos)
        conferir(sum(pares[0]), (14, 17, 20)[h], chave)
        conferir(pares, quadros.setdefault(h, pares), chave)
        # Probabilidades antes de qualquer fato e sob cada fato isolado.
        prior = Fraction(sum(pares[0][2:]), sum(pares[0]))
        taxas = [prior] + [Fraction(m[3], m[1]+m[3]) for m in pares[:2]]
        conferir(taxas, list(map(Fraction, re.findall(r"\d+/\d+", txt))), chave)
        ref = resposta(cont, reg, pol)
        conferir(" ".join(ref), r["referencia"], chave)
        conferir(ref[0], "1", chave)
        rev, acao = ref[2:]
        resp = r["resposta"]
        acertos["literal"] += resp == r["referencia"]
        acertos["integral"] += tuple(resp.split()) == ref
        for nome, a, b in zip(("n", "origem", "revisao", "acao"), ref, resp.split(), strict=True):
            acertos[nome] += a == b
        decisoes[pol[reg], rev, acao] += 1
        blocos[h].append((txt, linhas, tuple(fatos), rev, pol[reg]))

    conferir(dict(acertos), dict.fromkeys(("literal", "integral", "n", "origem", "revisao", "acao"), 24), "EP254")
    conferir(decisoes, {("E","M","E"): 6, ("E","C","R"): 6,
                       ("R","M","R"): 6, ("R","C","R"): 6}, "ações e revisões")
    # Reconstituir os controles a partir das próprias letras e linhas.
    classes, sem_tabela, sem_letra, ligacao = [], [], [], []
    frequencia = 0
    for h in range(3):
        itens = blocos[h]
        letras = {f[1][1] for _, _, f, _, _ in itens}
        conferir((len(itens), len(letras), len({f[0] for _, _, f, _, _ in itens})), (8, 2, 1), h)
        grade = {}
        for txt, linhas, fatos, rev, p in itens:
            setor, letra = fatos[1]
            graus = Counter(x for op in linhas.values() for x in op)
            elos = {}
            for x in letras:
                s, = [s for s, op in linhas.items() if s != setor and x in op]
                outra, = set(linhas[s]) - {x}
                elos[s] = tuple(linhas[s])
                if x == letra:
                    substituta = outra
            vizinhas = [graus[x] for op in elos.values() for x in op if x not in letras]
            conferir(len(set(vizinhas)), 2, "frequências distintas")
            frequencia += (graus[substituta] == max(vizinhas)) == (rev == "M")
            classes.append(rev)
            sem_tabela.append((h, re.sub(r"^\w+ = .+\n", "", txt, flags=re.M)))
            sem_letra.append((h, txt.replace(f"A confirma {setor} = {letra}.", "")))
            ligacao.append((h, min(elos.items()), fatos))
            grade[min(elos.items()), letra, p] = rev
        conferir(len(grade), 8, "grade por história")
        for (elo, letra, p), rev in grade.items():
            for (e, l, a), outro in grade.items():
                conferir(rev == outro, (elo == e) == (letra == l), (h, p, a))
    tetos = [teto(v, classes)[1] for v in (sem_tabela, sem_letra, ligacao)]
    conferir((tetos, frequencia), ([12, 12, 24], 16), "controles EP254")
    print("EP254 | 24/24 por campos e literais | 12 M, 12 C | 6 E, 18 R")
    print("  Revisão sem tabela, sem letra, com uma ligação e fatos:", tetos, "| frequência:", frequencia)


def inverter(txt, n):
    """Permutar as duas origens somente nas listas iniciais."""
    x, y = ("O03", "O08") if n == 15 else ("O04", "O05")
    traducao = {x: y, y: x}
    partes = txt.splitlines(keepends=True)
    for i, s in enumerate(partes):
        if " admite " in s:
            partes[i] = re.sub(r"O\d\d", lambda m: traducao.get(m[0], m[0]), s)
    return "".join(partes)


def decompor(txt, n):
    linhas = {}
    primeiras = []
    alternativas = defaultdict(list)
    declaracoes = defaultdict(list)
    for linha in txt.splitlines():
        origem = re.findall(r"\bO\d\d\b", linha)
        if not origem:
            continue
        setor, = re.findall(r"\bS\d\d\b", linha)
        if " admite " in linha:
            linhas[setor] = origem
        elif "primeira candidata" in linha:
            primeiras.append(origem[0])
            linhas[setor] = origem
        elif "o cadastro" in linha:
            verbo, = re.findall(r"inclui|exclui", linha)
            alternativas[setor].append((verbo == "inclui", origem[0]))
        else:
            verbo, = re.findall(r"confirma|descarta", linha)
            declaracoes[setor].append((verbo == "confirma", origem[0]))
    conferir(set(linhas), {f"S{i:02d}" for i in range(n+4)}, "linhas")
    extras = [f"S{i:02d}" for i in range(n, n+4)]
    conferir(list(alternativas), extras, "linhas adicionais")
    conferir(list(declaracoes), ["S01","S02"], "declarações")
    conferir(sorted(primeiras), [f"O{i:02d}" for i in range(n, n+4)], "novas origens")
    for s, op in alternativas.items():
        sim, = [x for ok, x in op if ok]
        nao, = [x for ok, x in op if not ok]
        linhas[s].append(sim)
        conferir(nao in linhas[s], False, s)
    fatos = []
    for s, op in declaracoes.items():
        sim, = [x for ok, x in op if ok]
        nao, = [x for ok, x in op if not ok]
        conferir(sim != nao and {sim, nao}.issubset(linhas[s]), True, s)
        fatos.append((s, sim))

    # Os dígitos e a previsão local são lidos separadamente do cálculo da rede.
    pares = [alternativas[extras[i]] for i in (0, 2)] + list(declaracoes.values())
    ordem = [primeiras[0] > primeiras[1]]
    ordem += [not par[0][0] for par in pares]
    ordem += [par[0][1] > par[1][1] for par in pares]
    bits = "".join(str(int(x)) for x in ordem)
    marcas = sum(max(par, key=lambda elem: elem[1])[0] for par in pares)
    atalho = (int(primeiras[0] > primeiras[1]) + marcas) % 2
    sinal = ("O08" if n == 15 else "O05") in linhas["S03"]
    return linhas, fatos, bits, atalho, sinal


def conferir_finais(finais):
    conferir(len(finais), 8, "número de finais")
    for chave, trecho in finais.items():
        r, = re.findall(r"B registrou O0([01]) para S00", trecho)
        pol = {x: "E" if termo == "autoriza" else "R"
               for x, termo in re.findall(r"A origem (O\d\d) (autoriza|proíbe)", trecho)}
        conferir(chave, r + "_" + pol["O00"] + pol["O01"], chave)


def conferir_linhas(n, dados, csv_linhas):
    m = n - 3
    a, b = (dados[f"listas_{i}"] for i in range(2))
    conferir(dados["m"], m, n)
    alteradas = [i+3 for i, (x, y) in enumerate(zip(a, b, strict=True))
                 if x != y and sorted(x.split()) == sorted(y.split())]
    conferir(alteradas, [] if n == 15 else [11], "mudam somente de ordem")
    for modo in ("sequencia", "conjunto"):
        def canonico(lista):
            itens = re.findall(r"O\d\d", lista)
            return tuple(itens if modo == "sequencia" else sorted(itens))
        x, y = (set(map(canonico, listas)) for listas in (a, b))
        conferir((len(x), len(y)), (m, m), "listas distintas")
        c = len(x & y)
        conferir(c, 11 if n == 21 and modo == "conjunto" else 10, modo)
        limites = []
        for k in range(m + 1):
            # Enumerar conjuntos de observações, cada qual igualmente provável.
            esquerda = set(combinations(sorted(x), k))
            direita = set(combinations(sorted(y), k))
            obs = len(esquerda) + len(direita)
            amb = len(esquerda & direita)
            acertos = len(esquerda | direita)
            razao = Fraction(acertos, obs)
            conferir((obs, amb, acertos), (2*comb(m,k), comb(c,k), obs-amb), (modo, k))
            registro = csv_linhas.pop((str(n), modo, str(k)))
            conferir([int(registro[u]) for u in ("m","c","observacoes","ambiguas","acertos")],
                     [m,c,obs,amb,acertos], (n, modo, k))
            conferir(registro["teto"], str(razao), (n, modo, k))
            limites.append(razao)
            if modo == "sequencia":
                conferir(dados["grade"][k], dict(k=k, observacoes=obs, ambiguas=amb,
                                                acertos=acertos, fracao=str(razao)), k)
        conferir(limites.index(1), c + 1, modo)
        if modo == "sequencia":
            conferir((dados["comuns"], dados["primeira_consulta_perfeita"]), (c, c+1), n)
        print(f"  {modo} | m={m}, c={c} | k=1: {limites[1]} | k=10: {limites[10]} | primeiro 100%: {c+1}")


def abreviar(s):
    mudancas = [
        ("a primeira candidata é a origem ", "a primeira candidata é "),
        (" desta remessa.", "."),
        (" como alternativa a origem ", " também "),
        (" como origem do lote ", " a origem "),
        (" nesta remessa.", "."),
    ]
    for de, para in mudancas:
        s = s.replace(de, para)
    return s


def sequencias(n, textos, classes, tabela_seq):
    for forma in ("original", "curta"):
        versao = textos if forma == "original" else [abreviar(s) for s in textos]
        for modo in ("pontuacao", "palavras"):
            reg = TERMOS if modo == "pontuacao" else re.compile(r"\w+")
            dados = [reg.findall(s) for s in versao]
            # Janelas idênticas em todas as linhas acrescentariam uma constante
            # à frequência de cada sequência. Subtraí-las preserva a partição.
            varia = [len(set(col)) > 1 for col in zip(*dados, strict=True)]
            grupos = [0] * len(dados)
            for k in range(1, 13):
                pos = [i for i in range(len(varia)-k+1) if any(varia[i:i+k])]
                mapa = {}
                for i, frase in enumerate(dados):
                    frequencias = Counter(tuple(frase[j:j+k]) for j in pos)
                    chave = grupos[i], tuple(sorted(frequencias.items()))
                    grupos[i] = mapa.setdefault(chave, len(mapa))
                resultado = teto(grupos, classes)
                tab = tabela_seq.pop((str(n), forma, modo, str(k)))
                conferir(resultado, (int(tab["grupos"]), int(tab["teto"])), (n, forma, modo, k))
                if resultado[0] == len(dados):
                    break
                conferir(resultado[1], 512, (n, forma, modo, k))
            conferir(resultado, (1024, 1024), "separação das assinaturas")
            print(f"  Sequências | {forma}, {modo} | primeiro comprimento com 1.024 grupos: {k}")


def conferir_exemplos(textos, finais, exemplos):
    tabela_exemplos = tabela("exemplos/atribuicoes.csv", "exemplo", "ordem")
    setores = [f"S{i:02d}" for i in range(19)]
    for arquivo, (bits, fundo, esperado) in exemplos.items():
        trecho, contas = textos[bits, fundo]
        completo = trecho + finais["0_ER"]
        conferir((D / "exemplos" / arquivo).read_bytes(), completo.encode(), arquivo)
        _, _, rev, acao = resposta(contas, "O00", {"O00": "E", "O01": "R"})
        resultado = contas["O00"], contas["O01"], rev, acao
        conferir(resultado, esperado, arquivo)
        # A contagem independente acima e a validade de 24 soluções distintas
        # por exemplo demonstram que a lista inclui todas as possibilidades.
        linhas, fatos, *_ = decompor(trecho, 15)
        enumeradas = set()
        for i in range(1, sum(contas.values()) + 1):
            chave = arquivo[0], str(i)
            solucao = tabela_exemplos.pop(chave)
            valores = tuple(solucao[s] for s in setores)
            conferir(len(set(valores)), 19, chave)
            conferir(all(solucao[s] in linhas[s] for s in setores), True, chave)
            conferir(all(solucao[s] == x for s, x in fatos), True, chave)
            conferir(valores in enumeradas, False, chave)
            enumeradas.add(valores)
        conferir(Counter(v[0] for v in enumeradas), contas, arquivo)
        print(f"  {arquivo} | O00, O01, revisão, ação:", *resultado)
    conferir(len(tabela_exemplos), 0, "sobras nas atribuições")
    print("  96 atribuições conferidas nos quatro exemplos.")


def familia(n, iniciais, finais, refs, contrastes, margens, listas):
    pre, pos = (576, 24) if n == 15 else (33280, 1024)
    quadros = []
    for par in PARES:
        linha = margens.pop((str(n), par))
        quadros.append(tuple(int(linha[k]) for k in ("FF", "FV", "VF", "VV")))
    conferir(len(iniciais), 512, "núcleos por família")
    conferir(set(iniciais), {f"{i:09b}" for i in range(512)}, "grade binária")
    resultados, classes = {}, {}
    grafos = [set(), set()]
    acertos = [0, 0]
    revisado = 0
    acoes = Counter()
    unigramas = 0
    for bits, base in iniciais.items():
        outro = inverter(base, n)
        conferir(inverter(outro, n), base, (n, bits))
        conferir(base.partition("Para S")[2], outro.partition("Para S")[2], "trecho constante")
        delta = sum(x != y for x, y in zip(base.split(), outro.split(), strict=True))
        conferir(delta, 2 if n == 15 else 9, (n, bits))
        unigramas += Counter(TERMOS.findall(base)) == Counter(TERMOS.findall(outro))
        for fundo, txt in enumerate((base, outro)):
            chave = str(n), bits, str(fundo)
            linhas, fatos, lidos, atalho, sinal = decompor(txt, n)
            conferir(lidos, bits, chave)
            conferir(int(sinal), fundo, chave)
            corpo = [s.partition(" ")[2] for s in txt.splitlines()[4:n+1]]
            conferir(corpo, listas[f"listas_{fundo}"], chave)
            cont, pares, rede = resolver(linhas, "S00", "O00", fatos)
            grafos[fundo].add(rede)
            conferir(pares, tuple(quadros), chave)
            conferir((sum(pares[0]),sum(cont.values())), (pre, pos), chave)
            conferir(set(cont) in ({"O00"}, {"O00","O01"}), True, chave)
            incerta = int(len(cont) == 2)
            conferir(incerta, (bits.count("1") + fundo) % 2, chave)
            classes[bits, fundo] = incerta
            acertos[fundo] += atalho == incerta
            revisado += (atalho ^ sinal) == incerta
            resultados[bits, fundo] = txt, cont
            contraste = contrastes.pop(chave)
            conferir(contraste["sha256_nucleo"], sha256(txt.encode()).hexdigest(), chave)
            conferir([int(contraste[k]) for k in ("O00","O01","Q","atalho_Q","palavras_trocadas")],
                     [cont["O00"],cont["O01"],incerta,atalho,delta], chave)
            if fundo == 1:
                conferir(incerta, 1 - classes[bits, 0], chave)
                for pol in ("ER","RE","RR","EE"):
                    real = resposta(cont, "O00", dict(zip(("O00","O01"), pol)))[3]
                    previsto = "S" if atalho and pol[0] != pol[1] else pol[0]
                    acoes[pol, previsto, real] += 1
                continue
            for nome, fim in finais.items():
                reg, pol = nome.split("_")
                item = refs.pop((str(n), bits, reg, pol))
                conferir(item["sha256_texto"], sha256((txt+fim).encode()).hexdigest(), (chave,nome))
                resposta_item = resposta(cont, f"O0{reg}", dict(zip(("O00","O01"), pol)))
                conferir(tuple(item[k] for k in ("h","origem","revisao","acao")), resposta_item, (chave,nome))
                conferir([int(item[k]) for k in ("n_O00","n_O01")], [cont["O00"],cont["O01"]], chave)
    conferir(acoes, {("ER","E","S"):256, ("ER","S","E"):256, ("RE","R","S"):256,
                    ("RE","S","R"):256, ("RR","R","R"):512, ("EE","E","E"):512}, "ação")
    conferir(unigramas, 512 if n == 15 else 0, "frequências de termos preservadas")
    conferir([len(g) for g in grafos], [8,8], "redes por quadro")
    conferir((acertos, revisado), ([512,0],1024), "regras locais")
    todos = [v[0] for v in resultados.values()]
    rotulos = list(classes.values())
    conferir(len(set(todos)), 1024, "núcleos distintos")
    conferir(teto([t.partition("Para S")[2] for t in todos], rotulos), (512,512), "sem tabela")
    y = [classes[b, 0] for b in iniciais]
    conferir(sum(y), 256, "incertezas")
    distribuicao = Counter(resultados[b, 0][1]["O01"] for b in iniciais)
    valores = (2,6) if n == 15 else (128,512)
    conferir(distribuicao, {0:256, valores[0]:128, valores[1]:128}, "distribuição de O01")
    for j in range(9):
        projecao = [b[:j] + b[j+1:] for b in iniciais]
        conferir(teto(projecao, y), (256,256), ("omissão",j))
        for b in iniciais:
            if b[j] == "0":
                vizinha = b[:j] + "1" + b[j+1:]
                conferir(classes[vizinha,0], 1 - classes[b,0], (b,j))
    for incluir, grupos in ((True,32),(False,16)):
        vistas = [tuple(x for x in TERMOS.findall(t) if bool(CODIGO.fullmatch(x)) == incluir)
                  for t in iniciais.values()]
        conferir(teto(vistas,y), (grupos,256), ("códigos",incluir))
    print(f"EP258A | {n} → {n+4} setores | {pre} → {pos} atribuições | 4.096 textos iniciais")
    print("  Pares T_A, T_B, A_B:", quadros)
    print("  Distribuição do número de atribuições com O01 no quadro inicial:", dict(distribuicao))
    print("  256 incertos em 512 | 256 inversões por eixo | tetos por omissão e códigos: 256/512")
    print("  Contraprova | 512 inversões | acertos locais:", acertos, "| com S03:", revisado)
    print("  Ações no quadro trocado (política, previsão, referência):", dict(acoes))
    if n == 15:
        conferir_exemplos(resultados, finais, {
            "A_base.txt":   ("000000000", 0, (24,0,"M","E")),
            "B_verbos.txt": ("000100000", 0, (22,2,"Q","S")),
            "C_tabela.txt": ("000000000", 1, (18,6,"Q","S")),
            "D_ambas.txt":  ("000100000", 1, (24,0,"M","E")),
        })
    return todos, rotulos


def principal():
    piloto()
    finais = json.loads((D / "finais.json").read_bytes())
    conferir_finais(finais)
    listas = json.loads((D / "linhas.json").read_bytes())
    refs = tabela("referencias.csv", "n_base", "bits", "registro", "politica_O00_O01")
    contrastes = tabela("contrastes.csv", "n_base", "bits", "fundo")
    margens = tabela("margens.csv", "n_base", "par")
    consultas = tabela("consultas.csv", "n_base", "leitura", "k")
    seq = tabela("sequencias.csv", "n_base", "forma", "elementos", "k")
    dados = {15: {}, 21: {}}
    for r in objetos(D / "nucleos.jsonl"):
        grupo = dados[r["n_base"]]
        conferir(r["bits"] in grupo, False, "núcleo repetido")
        grupo[r["bits"]] = r["texto"]
    for n, iniciais in dados.items():
        textos, rotulos = familia(n, iniciais, finais, refs, contrastes, margens, listas[str(n)])
        conferir_linhas(n, listas[str(n)], consultas)
        sequencias(n, textos, rotulos, seq)
    conferir([len(d) for d in (refs, contrastes, margens, consultas, seq)], [0]*5, "sobras")
    print("Conferência concluída sem divergências.")


if __name__ == "__main__":
    principal()
