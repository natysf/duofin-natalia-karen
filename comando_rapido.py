from datetime import datetime
import re
import unicodedata


def normalizar_meio_pagamento(meio: str) -> str:
    """Remove sufixos antigos como '(Eu)' e colapsa titulares repetidos como '(Natália) (Natália)'."""
    if not isinstance(meio, str) or not meio.strip():
        return "Não informado"

    texto = meio.strip()
    texto = re.sub(r"\s*\(Eu\)\s*", " ", texto).strip()
    texto = re.sub(r"(\([^)]+\))\s*\1", r"\1", texto).strip()
    texto = re.sub(r"\s{2,}", " ", texto)
    return texto


def _normalizar_texto(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto)
    texto = "".join(ch for ch in texto if not unicodedata.combining(ch))
    return texto.lower().strip()


def _formatar_nome_cartao(dados_cartao: dict) -> str:
    nome = str(dados_cartao.get("nome", "")).strip()
    titular = str(dados_cartao.get("titular", "")).strip()
    if titular and f"({titular.lower()})" not in nome.lower():
        return normalizar_meio_pagamento(f"{nome} ({titular})")
    return normalizar_meio_pagamento(nome)


def listar_cartoes_resumo(cartoes: dict) -> list[str]:
    if not cartoes:
        return []
    nomes = [_formatar_nome_cartao(d) for d in cartoes.values()]
    return list(dict.fromkeys(nomes))


def interpretar_comando_rapido(comando: str, cartoes: dict, pagador_padrao: str = "Natália") -> dict:
    """Interpreta comandos rápidos como:
    - 'Mercado 180 nubank 60/40 2x'
    - 'Aluguel 2000 @casal 60/40 fixo #Moradia/Contas'
    - 'Gasolina 95 sicredi karen 50/50'
    """
    if not comando or not comando.strip():
        raise ValueError("Digite um comando para lançar.")

    texto_original = " ".join(comando.strip().split())
    tokens = texto_original.split()

    categoria = "Outros"
    pagador = pagador_padrao
    divisao = "Proporcional (60/40)"
    parcelas = 1
    recorrente = False
    valor_total = None
    cartao_escolhido = None
    meio_escolhido = None
    tokens_restantes = []

    for tok in tokens:
        tok_norm = _normalizar_texto(tok)

        # Categoria com #
        if tok.startswith("#") and len(tok) > 1:
            categoria = tok[1:].replace("_", " ").strip().title()
            continue

        # Pagador com @
        if tok.startswith("@") and len(tok) > 1:
            alvo = _normalizar_texto(tok[1:])
            if alvo in ("natalia", "natália", "eu"):
                pagador = "Natália"
                continue
            if alvo == "karen":
                pagador = "Karen"
                continue
            if alvo in ("casal", "conjunto", "ambos"):
                pagador = "Casal"
                continue

        # Parcelas: 2x, 3x, 12x...
        m_parc = re.fullmatch(r"(\d{1,2})x", tok_norm)
        if m_parc:
            qtd = int(m_parc.group(1))
            if 1 <= qtd <= 60:
                parcelas = qtd
                continue

        # Recorrente / fixo
        if tok_norm in ("fixo", "recorrente", "mensal"):
            recorrente = True
            continue

        # Divisão explícita
        if tok_norm in ("60/40", "proporcional"):
            divisao = "Proporcional (60/40)"
            continue
        if tok_norm in ("50/50", "igual", "metade"):
            divisao = "Igual (50/50)"
            continue
        if tok_norm in ("ind-natalia", "ind-natália", "so-natalia", "só-natália", "natalia", "natália"):
            divisao = "Individual - Natália"
            continue
        if tok_norm in ("ind-karen", "so-karen", "só-karen", "karen"):
            divisao = "Individual - Karen"
            continue

        # Valor numérico (ex: 180, 180.50, 180,50, R$180,50)
        tok_valor = tok_norm.replace("r$", "").strip()
        if re.fullmatch(r"\d+(?:[.,]\d{1,2})?", tok_valor):
            if "," in tok_valor and "." in tok_valor:
                tok_valor = tok_valor.replace(".", "").replace(",", ".")
            else:
                tok_valor = tok_valor.replace(",", ".")
            val_num = float(tok_valor)
            if val_num > 0 and valor_total is None:
                valor_total = round(val_num, 2)
                continue

        tokens_restantes.append(tok)

    # Busca cartão correspondente nos tokens restantes
    tokens_finais_desc = []
    texto_restante_norm = _normalizar_texto(" ".join(tokens_restantes))

    melhor_match = None
    for dados_c in cartoes.values():
        nome_c_norm = _normalizar_texto(dados_c.get("nome", ""))
        tit_c_norm = _normalizar_texto(dados_c.get("titular", ""))
        if nome_c_norm and re.search(rf"\b{re.escape(nome_c_norm)}\b", texto_restante_norm):
            score = len(nome_c_norm)
            if tit_c_norm and re.search(rf"\b{re.escape(tit_c_norm)}\b", texto_restante_norm):
                score += len(tit_c_norm) + 10
            if melhor_match is None or score > melhor_match[0]:
                melhor_match = (score, dados_c)

    if melhor_match:
        cartao_escolhido = melhor_match[1]
        meio_escolhido = _formatar_nome_cartao(cartao_escolhido)
        palavras_remover = {
            _normalizar_texto(cartao_escolhido.get("nome", "")),
            _normalizar_texto(cartao_escolhido.get("titular", "")),
            "debito",
            "débito",
            "pix",
        }
        for t in tokens_restantes:
            if _normalizar_texto(t) not in palavras_remover:
                tokens_finais_desc.append(t)
    else:
        for t in tokens_restantes:
            if _normalizar_texto(t) not in ("debito", "débito", "pix"):
                tokens_finais_desc.append(t)

    if not meio_escolhido:
        if cartoes:
            primeiro = next(iter(cartoes.values()))
            cartao_escolhido = primeiro
            meio_escolhido = _formatar_nome_cartao(primeiro)
        else:
            meio_escolhido = normalizar_meio_pagamento(f"Débito| Pix ({pagador})")

    if valor_total is None or valor_total <= 0:
        raise ValueError("Não encontrei um valor válido no comando (ex: 'Mercado 180 nubank').")

    descricao = " ".join(tokens_finais_desc).strip()
    if not descricao:
        descricao = categoria

    return {
        "data_compra": datetime.today(),
        "descricao": descricao,
        "categoria": categoria,
        "pagador": pagador,
        "divisao": divisao,
        "meio": normalizar_meio_pagamento(meio_escolhido),
        "valor_total": valor_total,
        "parcelas": parcelas,
        "cartao": cartao_escolhido,
        "recorrente": recorrente,
    }