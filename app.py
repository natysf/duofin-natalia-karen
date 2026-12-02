import base64
from datetime import datetime
import json
import os
import re
import shutil
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

from duofin_template import DUOFIN_HTML_TEMPLATE
from sheets_storage import (
    carregar_config_sheets,
    carregar_dados_sheets,
    google_sheets_disponivel,
    salvar_config_sheets,
    salvar_dados_sheets,
)

ARQUIVO_EXCEL = "controle_gastos.xlsx"
ARQUIVO_BACKUP = "backup_controle_gastos.xlsx"
ARQUIVO_CARTOES = "cartoes.json"
ARQUIVO_METAS = "metas.json"
ARQUIVO_RECORRENTES = "recorrentes.json"
ARQUIVO_RECEITAS_FIXAS = "receitas_fixas.json"
ARQUIVO_PAGOS_MES = "pagos_mes.json"
FOTOS_CASAL = ["foto_casal.jpg", "foto_casal.jpeg", "foto_casal.png"]

CATEGORIAS_PADRAO = [
    "Apartamento", "Moradia/Contas", "Mercado", "Transporte", "Saúde",
    "Lazer", "Pets", "Educação", "Assinaturas", "Móveis e decoração",
    "Carro", "Viagem", "Impostos", "Outros", "Educação e Desenvolvimento",
    "Presente", "Beleza", "Renegociação", "Eletrônicos", "Lanches",
]

ENTRADAS_PADRAO = [
    "Salário", "13º", "14º", "15º", "PLR/Bônus", "Renda extra", "Reembolso", "Outros",
]

CARTOES_INICIAIS = {
    "nubank_natalia": {"nome": "Nubank", "titular": "Natália", "limite": 0.0, "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "latam_natalia": {"nome": "Latam", "titular": "Natália", "limite": 0.0, "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "mercado_pago_natalia": {"nome": "Mercado Pago", "titular": "Natália", "limite": 0.0, "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "sicredi_natalia": {"nome": "Sicredi", "titular": "Natália", "limite": 5000.0, "fechamento": 19, "vencimento": 3, "vence_mes_seguinte": True},
    "debito_pix_natalia": {"nome": "Débito| Pix", "titular": "Natália", "limite": 0.0, "fechamento": 31, "vencimento": 1, "vence_mes_seguinte": False},
    "pao_de_acucar_karen": {"nome": "Pão de Açucar", "titular": "Karen", "limite": 0.0, "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "carrefour_karen": {"nome": "Carrefour", "titular": "Karen", "limite": 0.0, "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "debito_pix_karen": {"nome": "Débito| Pix", "titular": "Karen", "limite": 0.0, "fechamento": 31, "vencimento": 1, "vence_mes_seguinte": False},
}

COLUNAS_DESPESAS = [
    "Data Compra", "Data Referência", "Mês Referência", "Pagador", "Divisão",
    "Parte Natália", "Parte Karen", "Meio Pagamento", "Parcela", "Descrição",
    "Categoria", "Valor", "Pago no Mês", "Data Pagamento",
]

COLUNAS_RECEITAS = [
    "Data", "Mês Referência", "Quem Recebeu", "Origem", "Descrição", "Valor",
]

GRADIENTES_CARTAO = {
    "nubank": "linear-gradient(135deg, #9333EA 0%, #7E22CE 55%, #581C87 100%)",
    "sicredi": "linear-gradient(135deg, #2E8B46 0%, #1F7A36 52%, #135224 100%)",
    "mercado pago": "linear-gradient(135deg, #272E36 0%, #1E242B 55%, #12161B 100%)",
    "latam": "linear-gradient(135deg, #DB2777 0%, #9E003F 55%, #4C0519 100%)",
    "pao de acucar": "linear-gradient(135deg, #133617 0%, #0B240E 55%, #041005 100%)",
    "pão de açucar": "linear-gradient(135deg, #133617 0%, #0B240E 55%, #041005 100%)",
    "carrefour": "linear-gradient(135deg, #F97316 0%, #EA580C 55%, #9A3412 100%)",
    "itau": "linear-gradient(135deg, #F97316 0%, #EC4899 55%, #7C3AED 100%)",
}

st.set_page_config(page_title="DuoFin — Natália & Karen", page_icon="💠", layout="wide")

st.markdown(
    """
    <style>
        .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
        }
        header[data-testid="stHeader"] {
            height: 2rem !important;
            min-height: 2rem !important;
            background: transparent !important;
        }
        footer { display: none !important; }
    </style>
    """,
    unsafe_allow_html=True,
)


def carregar_foto_casal_b64():
    for nome_arq in FOTOS_CASAL:
        if os.path.exists(nome_arq):
            with open(nome_arq, "rb") as f:
                return base64.b64encode(f.read()).decode("utf-8")
    return None


def normalizar_mes_ref(val: str) -> str:
    s = str(val or "").strip()
    if not s or s.lower() == "nan":
        return ""
    m = re.match(r"^(\d{4})-(\d{1,2})(?:-\d{1,2})?$", s)
    if m:
        return f"{int(m.group(1)):04d}-{int(m.group(2)):02d}"
    m_br = re.match(r"^(\d{1,2})/(\d{4})$", s)
    if m_br:
        return f"{int(m_br.group(2)):04d}-{int(m_br.group(1)):02d}"
    m_dt = re.match(r"^\d{1,2}/(\d{1,2})/(\d{4})$", s)
    if m_dt:
        return f"{int(m_dt.group(2)):04d}-{int(m_dt.group(1)):02d}"
    return s


def normalizar_meio(meio: str) -> str:
    if not isinstance(meio, str) or not meio.strip():
        return "Não informado"
    t = re.sub(r"\s*\(Eu\)\s*", " ", meio.strip()).strip()
    t = re.sub(r"(\([^)]+\))\s*\1", r"\1", t).strip()
    return re.sub(r"\s{2,}", " ", t)


def eh_debito_ou_pix(meio: str) -> bool:
    s = (meio or "").lower()
    return ("pix" in s) or ("débito" in s) or ("debito" in s)


def formatar_data_br(val: str, fallback: str = "") -> str:
    s = (val or "").strip()
    if not s:
        return fallback
    for fmt in ("%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(s, fmt).strftime("%d/%m/%Y")
        except ValueError:
            continue
    return s


def rotulo_cartao(c: dict) -> str:
    nome = normalizar_meio(str(c.get("nome", "")))
    tit = str(c.get("titular", "")).strip()
    if tit and f"({tit.lower()})" not in nome.lower():
        return normalizar_meio(f"{nome} ({tit})")
    return nome


def avancar_meses(ano: int, mes: int, qtd: int):
    total = (mes - 1) + qtd
    return ano + (total // 12), (total % 12) + 1


def mes_anterior_ym(ym: str) -> str:
    norm = normalizar_mes_ref(ym)
    if not re.match(r"^\d{4}-\d{2}$", norm):
        return ""
    ano, mes = map(int, norm.split("-"))
    ano_a, mes_a = avancar_meses(ano, mes, -1)
    return f"{ano_a:04d}-{mes_a:02d}"


def montar_data_segura(ano: int, mes: int, dia: int):
    if mes == 2:
        bissexto = (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0)
        dia_max = 29 if bissexto else 28
    elif mes in (4, 6, 9, 11):
        dia_max = 30
    else:
        dia_max = 31
    return datetime(ano, mes, min(dia, dia_max))


def calcular_partes(valor: float, divisao: str):
    if divisao == "Proporcional (60/40)":
        nat = round(valor * 0.60, 2)
        return nat, round(valor - nat, 2)
    if divisao == "Igual (50/50)":
        nat = round(valor * 0.50, 2)
        return nat, round(valor - nat, 2)
    if divisao in ("Individual - Natália", "Individual - Eu"):
        return round(valor, 2), 0.0
    return 0.0, round(valor, 2)


def regra_fixa_valida_no_mes(rec: dict, mes_ref: str) -> bool:
    if not rec.get("ativo", True):
        return False
    ini = normalizar_mes_ref(rec.get("inicio_mes", ""))
    fim = normalizar_mes_ref(rec.get("fim_mes", ""))
    if ini and mes_ref < ini:
        return False
    if fim and mes_ref > fim:
        return False
    return True


def selecionar_recorrentes_do_mes(recorrentes_lista: list, mes_ref: str) -> list:
    escolhidas = {}
    for rec in recorrentes_lista:
        if not regra_fixa_valida_no_mes(rec, mes_ref):
            continue
        chave = f"{rec.get('descricao', '')}|{normalizar_meio(rec.get('meio', ''))}"
        ini_atual = normalizar_mes_ref(rec.get("inicio_mes", ""))
        existente = escolhidas.get(chave)
        if not existente or ini_atual >= normalizar_mes_ref(existente.get("inicio_mes", "")):
            escolhidas[chave] = rec
    return list(escolhidas.values())


def calcular_data_referencia_cartao(dt_compra: datetime, parcela_idx: int, cartao_obj: dict) -> datetime:
    fechamento = int(cartao_obj.get("fechamento", 20))
    vencimento = int(cartao_obj.get("vencimento", 28))
    vence_prox = bool(cartao_obj.get("vence_mes_seguinte", False))

    meses_ate_fechamento = 1 if dt_compra.day >= fechamento else 0
    meses_fatura = meses_ate_fechamento + (1 if vence_prox else 0)

    ano_i, mes_i = avancar_meses(dt_compra.year, dt_compra.month, meses_fatura + parcela_idx)
    return montar_data_segura(ano_i, mes_i, vencimento)


def gerar_parcelas_despesa(
    dt_compra: datetime,
    desc: str,
    cat: str,
    pagador: str,
    divisao: str,
    meio: str,
    valor_total: float,
    parcelas: int,
    cartoes_dict: dict,
    is_paid: bool = False,
    paid_date: str = "",
):
    valor_parcela = round(valor_total / parcelas, 2)
    diff_centavos = round(valor_total - (valor_parcela * parcelas), 2)
    meio_limpo = normalizar_meio(meio)
    eh_dp = eh_debito_ou_pix(meio_limpo)

    cartao_obj = None
    for c in cartoes_dict.values():
        if rotulo_cartao(c) == meio_limpo:
            cartao_obj = c
            break

    data_pg_fmt = formatar_data_br(paid_date, dt_compra.strftime("%d/%m/%Y")) if (eh_dp and is_paid) else ""

    linhas = []
    for i in range(parcelas):
        if cartao_obj and not eh_dp:
            dt_ref = calcular_data_referencia_cartao(dt_compra, i, cartao_obj)
        else:
            ano_p, mes_p = avancar_meses(dt_compra.year, dt_compra.month, i)
            dt_ref = montar_data_segura(ano_p, mes_p, dt_compra.day)

        val_atual = round(valor_parcela + diff_centavos, 2) if i == 0 else valor_parcela
        p_nat, p_kar = calcular_partes(val_atual, divisao)
        pago_linha = "Sim" if (eh_dp and is_paid and i == 0) else "Não"
        linhas.append({
            "Data Compra": dt_compra.strftime("%d/%m/%Y"),
            "Data Referência": dt_ref.strftime("%d/%m/%Y"),
            "Mês Referência": dt_ref.strftime("%Y-%m"),
            "Pagador": pagador,
            "Divisão": divisao,
            "Parte Natália": p_nat,
            "Parte Karen": p_kar,
            "Meio Pagamento": meio_limpo,
            "Parcela": f"{i + 1}/{parcelas}",
            "Descrição": desc,
            "Categoria": cat,
            "Valor": val_atual,
            "Pago no Mês": pago_linha,
            "Data Pagamento": data_pg_fmt if pago_linha == "Sim" else "",
        })
    return linhas


def carregar_json(caminho, padrao):
    if google_sheets_disponivel():
        return carregar_config_sheets(os.path.splitext(os.path.basename(caminho))[0], padrao)
    if os.path.exists(caminho):
        with open(caminho, "r", encoding="utf-8") as f:
            return json.load(f)
    return padrao


def salvar_json(caminho, dados):
    if google_sheets_disponivel():
        salvar_config_sheets(os.path.splitext(os.path.basename(caminho))[0], dados)
    with open(caminho, "w", encoding="utf-8") as f:
        json.dump(dados, f, indent=4, ensure_ascii=False)


def carregar_dados():
    if google_sheets_disponivel():
        df_d, df_r = carregar_dados_sheets(tuple(COLUNAS_DESPESAS), tuple(COLUNAS_RECEITAS))
    elif os.path.exists(ARQUIVO_EXCEL):
        excel = pd.ExcelFile(ARQUIVO_EXCEL)
        df_d = pd.read_excel(excel, sheet_name="Despesas") if "Despesas" in excel.sheet_names else pd.DataFrame(columns=COLUNAS_DESPESAS)
        df_r = pd.read_excel(excel, sheet_name="Receitas") if "Receitas" in excel.sheet_names else pd.DataFrame(columns=COLUNAS_RECEITAS)
    else:
        df_d, df_r = pd.DataFrame(columns=COLUNAS_DESPESAS), pd.DataFrame(columns=COLUNAS_RECEITAS)

    for col in COLUNAS_DESPESAS:
        if col not in df_d.columns:
            if col in ("Parte Natália", "Parte Karen", "Valor"):
                df_d[col] = 0.0
            elif col == "Pago no Mês":
                df_d[col] = "Não"
            else:
                df_d[col] = ""

    for col in COLUNAS_RECEITAS:
        if col not in df_r.columns:
            df_r[col] = 0.0 if col == "Valor" else ""

    df_d["Meio Pagamento"] = df_d["Meio Pagamento"].apply(normalizar_meio)
    df_d["Mês Referência"] = df_d["Mês Referência"].apply(normalizar_mes_ref)
    df_r["Mês Referência"] = df_r["Mês Referência"].apply(normalizar_mes_ref)

    for c in ("Parte Natália", "Parte Karen", "Valor"):
        df_d[c] = pd.to_numeric(df_d[c], errors="coerce").fillna(0.0)
    df_r["Valor"] = pd.to_numeric(df_r["Valor"], errors="coerce").fillna(0.0)
    return df_d[COLUNAS_DESPESAS], df_r[COLUNAS_RECEITAS]


def salvar_dados(df_d, df_r):
    if os.path.exists(ARQUIVO_EXCEL):
        try:
            shutil.copy2(ARQUIVO_EXCEL, ARQUIVO_BACKUP)
        except OSError:
            pass
    df_d_limpo = df_d.copy()
    df_d_limpo["Meio Pagamento"] = df_d_limpo["Meio Pagamento"].apply(normalizar_meio)
    df_d_limpo["Mês Referência"] = df_d_limpo["Mês Referência"].apply(normalizar_mes_ref)
    df_r_limpo = df_r.copy()
    df_r_limpo["Mês Referência"] = df_r_limpo["Mês Referência"].apply(normalizar_mes_ref)
    if google_sheets_disponivel():
        salvar_dados_sheets(df_d_limpo, df_r_limpo, COLUNAS_DESPESAS, COLUNAS_RECEITAS)
    with pd.ExcelWriter(ARQUIVO_EXCEL, engine="openpyxl") as writer:
        df_d_limpo[COLUNAS_DESPESAS].to_excel(writer, sheet_name="Despesas", index=False)
        df_r_limpo[COLUNAS_RECEITAS].to_excel(writer, sheet_name="Receitas", index=False)


cartoes = carregar_json(ARQUIVO_CARTOES, CARTOES_INICIAIS)
metas = carregar_json(ARQUIVO_METAS, [])
recorrentes = carregar_json(ARQUIVO_RECORRENTES, [])
receitas_fixas = carregar_json(ARQUIVO_RECEITAS_FIXAS, [])
pagos_mes = carregar_json(ARQUIVO_PAGOS_MES, {})
df_despesas, df_receitas = carregar_dados()

aba_inicial = "dashboard"
mes_inicial = "all"

cmd_raw = st.query_params.get("duofin_cmd")
if cmd_raw:
    try:
        evento = json.loads(base64.b64decode(cmd_raw).decode("utf-8"))
        acao = evento.get("action")
        aba_inicial = evento.get("tab", "dashboard")

        if acao == "add_transaction":
            valor_total = float(evento["amount"])
            parcelas = max(1, int(evento.get("installments", 1)))
            dt = datetime.strptime(evento["date"], "%Y-%m-%d")
            is_fixed = bool(evento.get("isFixed", False))
            is_paid = bool(evento.get("isPaid", False))
            paid_date = str(evento.get("paidDate", "")).strip()

            if evento["tx_type"] == "expense":
                meio_n = normalizar_meio(evento["source"])
                eh_dp = eh_debito_ou_pix(meio_n)
                if is_fixed:
                    recorrentes.append({
                        "descricao": evento["desc"],
                        "categoria": evento["category"],
                        "valor": valor_total,
                        "pagador": evento["paidBy"],
                        "divisao": evento["division"],
                        "meio": meio_n,
                        "dia_mes": int(dt.day),
                        "inicio_mes": dt.strftime("%Y-%m"),
                        "fim_mes": "",
                        "ativo": True,
                    })
                    salvar_json(ARQUIVO_RECORRENTES, recorrentes)
                    if eh_dp and is_paid:
                        mes_k = dt.strftime("%Y-%m")
                        pagos_mes.setdefault(mes_k, {})[f"{evento['desc']}|{meio_n}"] = True
                        salvar_json(ARQUIVO_PAGOS_MES, pagos_mes)
                else:
                    novas_linhas = gerar_parcelas_despesa(
                        dt_compra=dt,
                        desc=evento["desc"],
                        cat=evento["category"],
                        pagador=evento["paidBy"],
                        divisao=evento["division"],
                        meio=meio_n,
                        valor_total=valor_total,
                        parcelas=parcelas,
                        cartoes_dict=cartoes,
                        is_paid=is_paid,
                        paid_date=paid_date,
                    )
                    df_despesas = pd.concat([df_despesas, pd.DataFrame(novas_linhas)], ignore_index=True)
                    salvar_dados(df_despesas, df_receitas)
                    mes_inicial = novas_linhas[0]["Mês Referência"]
            else:
                quem = "Conjunto" if evento["paidBy"] == "Casal" else evento["paidBy"]
                if is_fixed:
                    receitas_fixas.append({
                        "descricao": evento["desc"],
                        "origem": evento["category"],
                        "quem_recebeu": quem,
                        "valor": valor_total,
                        "dia_mes": int(dt.day),
                        "ativo": True,
                    })
                    salvar_json(ARQUIVO_RECEITAS_FIXAS, receitas_fixas)
                else:
                    nova_r = pd.DataFrame([{
                        "Data": dt.strftime("%d/%m/%Y"),
                        "Mês Referência": dt.strftime("%Y-%m"),
                        "Quem Recebeu": quem,
                        "Origem": evento["category"],
                        "Descrição": evento["desc"],
                        "Valor": round(valor_total, 2),
                    }])
                    df_receitas = pd.concat([df_receitas, nova_r], ignore_index=True)
                    salvar_dados(df_despesas, df_receitas)
                    mes_inicial = dt.strftime("%Y-%m")

        elif acao == "update_fixed_expense":
            idx_fe = int(evento["idx"])
            if 0 <= idx_fe < len(recorrentes):
                antiga = dict(recorrentes[idx_fe])
                inicio_novo = normalizar_mes_ref(evento.get("startMonth", "")) or datetime.today().strftime("%Y-%m")
                nova_regra = {
                    "descricao": str(evento.get("desc", antiga.get("descricao", ""))).strip(),
                    "categoria": str(evento.get("category", antiga.get("categoria", "Outros"))).strip(),
                    "valor": round(float(evento.get("amount", antiga.get("valor", 0)) or 0), 2),
                    "pagador": str(evento.get("paidBy", antiga.get("pagador", "Natália"))).strip(),
                    "divisao": str(evento.get("division", antiga.get("divisao", "Proporcional (60/40)"))).strip(),
                    "meio": normalizar_meio(str(evento.get("source", antiga.get("meio", "")))),
                    "dia_mes": max(1, min(31, int(evento.get("dayOfMonth", antiga.get("dia_mes", 10))))),
                    "inicio_mes": inicio_novo,
                    "fim_mes": "",
                    "ativo": True,
                }

                ini_antiga = normalizar_mes_ref(antiga.get("inicio_mes", ""))
                fim_antiga = normalizar_mes_ref(antiga.get("fim_mes", ""))

                if not ini_antiga or inicio_novo > ini_antiga:
                    # Preserva a regra antiga no histórico até o mês anterior a inicio_novo
                    antiga["fim_mes"] = mes_anterior_ym(inicio_novo)
                    recorrentes[idx_fe] = antiga
                    recorrentes.append(nova_regra)
                else:
                    # Caso edite a partir do próprio mês de início (ou anterior), mantém fim_mes original se houver
                    nova_regra["fim_mes"] = fim_antiga
                    recorrentes[idx_fe] = nova_regra

                salvar_json(ARQUIVO_RECORRENTES, recorrentes)

        elif acao == "edit_row":
            idx_ed = int(evento["rowIndex"])
            novo_val = round(float(evento.get("amount", 0) or 0), 2)
            nova_desc = str(evento.get("desc", "")).strip()
            nova_data_str = str(evento.get("date", "")).strip()

            try:
                dt_ed = datetime.strptime(nova_data_str, "%d/%m/%Y")
            except ValueError:
                dt_ed = datetime.strptime(nova_data_str, "%Y-%m-%d")

            data_fmt = dt_ed.strftime("%d/%m/%Y")
            mes_fmt = dt_ed.strftime("%Y-%m")

            if evento.get("tx_type") == "income":
                if 0 <= idx_ed < len(df_receitas):
                    df_receitas.loc[idx_ed, "Data"] = data_fmt
                    df_receitas.loc[idx_ed, "Mês Referência"] = mes_fmt
                    df_receitas.loc[idx_ed, "Quem Recebeu"] = evento.get("quemRecebeu", "Conjunto")
                    df_receitas.loc[idx_ed, "Origem"] = evento.get("category", "Outros")
                    df_receitas.loc[idx_ed, "Descrição"] = nova_desc
                    df_receitas.loc[idx_ed, "Valor"] = novo_val
                    salvar_dados(df_despesas, df_receitas)
                    mes_inicial = mes_fmt
            else:
                if 0 <= idx_ed < len(df_despesas):
                    div_ed = evento.get("division", "Proporcional (60/40)")
                    meio_ed = normalizar_meio(evento.get("source", ""))
                    eh_dp = eh_debito_ou_pix(meio_ed)
                    p_nat, p_kar = calcular_partes(novo_val, div_ed)
                    df_despesas.loc[idx_ed, "Data Referência"] = data_fmt
                    df_despesas.loc[idx_ed, "Mês Referência"] = mes_fmt
                    df_despesas.loc[idx_ed, "Pagador"] = evento.get("paidBy", "Natália")
                    df_despesas.loc[idx_ed, "Divisão"] = div_ed
                    df_despesas.loc[idx_ed, "Parte Natália"] = p_nat
                    df_despesas.loc[idx_ed, "Parte Karen"] = p_kar
                    df_despesas.loc[idx_ed, "Meio Pagamento"] = meio_ed
                    df_despesas.loc[idx_ed, "Descrição"] = nova_desc
                    df_despesas.loc[idx_ed, "Categoria"] = evento.get("category", "Outros")
                    df_despesas.loc[idx_ed, "Valor"] = novo_val

                    if eh_dp:
                        pago_ed = bool(evento.get("isPaid", False))
                        df_despesas.loc[idx_ed, "Pago no Mês"] = "Sim" if pago_ed else "Não"
                        df_despesas.loc[idx_ed, "Data Pagamento"] = formatar_data_br(evento.get("paidDate", ""), data_fmt) if pago_ed else ""
                    else:
                        if str(df_despesas.loc[idx_ed, "Pago no Mês"]).strip().lower() != "sim":
                            df_despesas.loc[idx_ed, "Pago no Mês"] = "Não"
                            df_despesas.loc[idx_ed, "Data Pagamento"] = ""

                    salvar_dados(df_despesas, df_receitas)
                    mes_inicial = mes_fmt

        elif acao == "toggle_paid_row":
            idx_p = int(evento["rowIndex"])
            if 0 <= idx_p < len(df_despesas) and eh_debito_ou_pix(str(df_despesas.loc[idx_p, "Meio Pagamento"])):
                pago_novo = bool(evento.get("isPaid", False))
                df_despesas.loc[idx_p, "Pago no Mês"] = "Sim" if pago_novo else "Não"
                df_despesas.loc[idx_p, "Data Pagamento"] = formatar_data_br(evento.get("paidDate", ""), datetime.today().strftime("%d/%m/%Y")) if pago_novo else ""
                salvar_dados(df_despesas, df_receitas)

        elif acao == "pay_card_invoice":
            card_lbl = normalizar_meio(str(evento.get("cardLabel", "")))
            mes_fat = normalizar_mes_ref(str(evento.get("month", "")))
            pago_fat = bool(evento.get("isPaid", True))
            if card_lbl and not df_despesas.empty:
                mask = df_despesas["Meio Pagamento"] == card_lbl
                if mes_fat:
                    mask = mask & (df_despesas["Mês Referência"] == mes_fat)
                if mask.any():
                    hoje_str = datetime.today().strftime("%d/%m/%Y")
                    df_despesas.loc[mask, "Pago no Mês"] = "Sim" if pago_fat else "Não"
                    df_despesas.loc[mask, "Data Pagamento"] = hoje_str if pago_fat else ""
                    salvar_dados(df_despesas, df_receitas)

        elif acao == "toggle_fixed_paid":
            m_ref = normalizar_mes_ref(str(evento.get("month", "")))
            f_key = str(evento.get("fixedKey", "")).strip()
            meio_f = f_key.split("|", 1)[1] if "|" in f_key else f_key
            if m_ref and f_key and eh_debito_ou_pix(meio_f):
                pagos_mes.setdefault(m_ref, {})[f_key] = bool(evento.get("isPaid", False))
                salvar_json(ARQUIVO_PAGOS_MES, pagos_mes)

        elif acao == "delete_row":
            idx_del = int(evento["rowIndex"])
            delete_all = bool(evento.get("deleteAllInstallments", False))
            if evento.get("tx_type") == "income":
                if 0 <= idx_del < len(df_receitas):
                    df_receitas = df_receitas.drop(index=idx_del).reset_index(drop=True)
                    salvar_dados(df_despesas, df_receitas)
            else:
                if 0 <= idx_del < len(df_despesas):
                    if delete_all:
                        alvo = df_despesas.loc[idx_del]
                        parc_str = str(alvo["Parcela"]).strip()
                        total_p = parc_str.split("/")[1] if "/" in parc_str else ""
                        mask_grupo = (
                            (df_despesas["Data Compra"].astype(str) == str(alvo["Data Compra"]))
                            & (df_despesas["Descrição"].astype(str) == str(alvo["Descrição"]))
                            & (df_despesas["Meio Pagamento"].astype(str) == str(alvo["Meio Pagamento"]))
                        )
                        if total_p:
                            mask_grupo = mask_grupo & df_despesas["Parcela"].astype(str).str.endswith(f"/{total_p}")
                        df_despesas = df_despesas[~mask_grupo].reset_index(drop=True)
                    else:
                        df_despesas = df_despesas.drop(index=idx_del).reset_index(drop=True)
                    salvar_dados(df_despesas, df_receitas)

        elif acao in ("add_card", "update_card"):
            nome_c = str(evento.get("name", "")).strip()
            tit_c = str(evento.get("holder", "Natália")).strip()
            lim_c = max(0.0, float(evento.get("limit", 0) or 0))
            fech_c = max(1, min(31, int(evento.get("closingDay", 20))))
            venc_c = max(1, min(31, int(evento.get("dueDay", 28))))
            prox_c = bool(evento.get("nextMonth", False))
            if nome_c:
                if acao == "update_card" and evento.get("cardId") in cartoes:
                    cid = evento["cardId"]
                    antigo_rotulo = rotulo_cartao(cartoes[cid])
                else:
                    slug = re.sub(r"[^a-z0-9]+", "_", f"{nome_c}_{tit_c}".lower()).strip("_") or "cartao"
                    cid = slug
                    cont = 2
                    while cid in cartoes:
                        cid = f"{slug}_{cont}"
                        cont += 1
                    antigo_rotulo = None

                novo_dict = {
                    "nome": nome_c,
                    "titular": tit_c,
                    "limite": lim_c,
                    "fechamento": fech_c,
                    "vencimento": venc_c,
                    "vence_mes_seguinte": prox_c,
                }
                cartoes[cid] = novo_dict
                novo_rotulo = rotulo_cartao(novo_dict)
                salvar_json(ARQUIVO_CARTOES, cartoes)

                if not df_despesas.empty and not eh_debito_ou_pix(novo_rotulo):
                    rotulos_alvo = {novo_rotulo}
                    if antigo_rotulo:
                        rotulos_alvo.add(antigo_rotulo)
                    mask = df_despesas["Meio Pagamento"].isin(rotulos_alvo)
                    if mask.any():
                        for idx_m in df_despesas[mask].index:
                            df_despesas.loc[idx_m, "Meio Pagamento"] = novo_rotulo
                            dt_c_str = str(df_despesas.loc[idx_m, "Data Compra"]).strip()
                            parc_str = str(df_despesas.loc[idx_m, "Parcela"]).strip()
                            try:
                                dt_c = datetime.strptime(dt_c_str, "%d/%m/%Y")
                                p_num = int(parc_str.split("/")[0]) - 1 if "/" in parc_str else 0
                                dt_nova_ref = calcular_data_referencia_cartao(dt_c, max(0, p_num), novo_dict)
                                df_despesas.loc[idx_m, "Data Referência"] = dt_nova_ref.strftime("%d/%m/%Y")
                                df_despesas.loc[idx_m, "Mês Referência"] = dt_nova_ref.strftime("%Y-%m")
                            except Exception:
                                pass
                        salvar_dados(df_despesas, df_receitas)

        elif acao == "delete_card":
            cid_del = evento.get("cardId")
            if cid_del in cartoes:
                cartoes.pop(cid_del)
                salvar_json(ARQUIVO_CARTOES, cartoes)

        elif acao == "delete_fixed_income":
            idx_fi = int(evento["idx"])
            if 0 <= idx_fi < len(receitas_fixas):
                receitas_fixas.pop(idx_fi)
                salvar_json(ARQUIVO_RECEITAS_FIXAS, receitas_fixas)

        elif acao == "delete_fixed_expense":
            idx_fe = int(evento["idx"])
            if 0 <= idx_fe < len(recorrentes):
                recorrentes.pop(idx_fe)
                salvar_json(ARQUIVO_RECORRENTES, recorrentes)

        elif acao == "create_goal":
            if evento.get("name"):
                metas.append({
                    "nome": str(evento["name"]).strip(),
                    "alvo": max(0.01, float(evento.get("target", 0) or 0)),
                    "guardado": max(0.0, float(evento.get("current", 0) or 0)),
                })
                salvar_json(ARQUIVO_METAS, metas)

        elif acao == "contribute_goal":
            g_idx = int(evento["goalIdx"])
            val_ap = float(evento["amount"])
            if 0 <= g_idx < len(metas) and val_ap > 0:
                metas[g_idx]["guardado"] = round(float(metas[g_idx].get("guardado", 0.0)) + val_ap, 2)
                salvar_json(ARQUIVO_METAS, metas)

    except Exception as exc:
        st.error(f"Erro ao processar ação: {exc}")
    finally:
        st.query_params.clear()
        st.rerun()

hoje_mes = datetime.today().strftime("%Y-%m")
meses_set = (
    set(df_despesas["Mês Referência"].dropna().astype(str))
    | set(df_receitas["Mês Referência"].dropna().astype(str))
)
meses_set = {m for m in meses_set if re.match(r"^\d{4}-\d{2}$", m)}
if not meses_set:
    meses_set.add(hoje_mes)
meses_ordenados = sorted(meses_set)

tx_payload = []
for idx_row, row in df_despesas.iterrows():
    meio_v = str(row["Meio Pagamento"])
    desc_v = str(row["Descrição"])
    paid_v = str(row.get("Pago no Mês", "Não")).strip().lower() in ("sim", "true", "1")
    paid_dt_v = str(row.get("Data Pagamento", "")).strip() if paid_v else ""
    tx_payload.append({
        "rowIndex": int(idx_row),
        "type": "expense",
        "amount": float(row["Valor"]),
        "desc": desc_v,
        "date": str(row["Data Referência"]),
        "buyDate": str(row["Data Compra"]),
        "month": str(row["Mês Referência"]),
        "category": str(row["Categoria"]),
        "source": meio_v,
        "divisao": str(row["Divisão"]),
        "pagador": str(row["Pagador"]),
        "parteNatalia": float(row["Parte Natália"]),
        "parteKaren": float(row["Parte Karen"]),
        "parcela": str(row["Parcela"]),
        "isPaid": paid_v,
        "paidDate": paid_dt_v,
        "isFixed": False,
    })

for mes_ref in meses_ordenados:
    ano_m, num_m = mes_ref.split("-")
    paid_m_dict = pagos_mes.get(mes_ref, {})
    for rec in selecionar_recorrentes_do_mes(recorrentes, mes_ref):
        meio_r = normalizar_meio(rec["meio"])
        chave_r = f"{rec['descricao']}|{meio_r}"
        ja_tem = (
            not df_despesas.empty
            and (
                (df_despesas["Mês Referência"] == mes_ref)
                & (df_despesas["Descrição"] == rec["descricao"])
                & (df_despesas["Meio Pagamento"] == meio_r)
            ).any()
        )
        if not ja_tem:
            p_nat, p_kar = calcular_partes(float(rec["valor"]), rec["divisao"])
            paid_r = bool(paid_m_dict.get(chave_r, False)) if eh_debito_ou_pix(meio_r) else False
            tx_payload.append({
                "type": "expense",
                "amount": float(rec["valor"]),
                "desc": str(rec["descricao"]),
                "date": f"{int(rec.get('dia_mes', 10)):02d}/{num_m}/{ano_m}",
                "month": mes_ref,
                "category": str(rec["categoria"]),
                "source": meio_r,
                "divisao": str(rec["divisao"]),
                "pagador": str(rec["pagador"]),
                "parteNatalia": p_nat,
                "parteKaren": p_kar,
                "parcela": "Recorrente",
                "isPaid": paid_r,
                "paidDate": f"{int(rec.get('dia_mes', 10)):02d}/{num_m}/{ano_m}" if paid_r else "",
                "isFixed": True,
            })

for idx_r_row, r_row in df_receitas.iterrows():
    tx_payload.append({
        "rowIndex": int(idx_r_row),
        "type": "income",
        "amount": float(r_row["Valor"]),
        "desc": str(r_row["Descrição"]),
        "date": str(r_row["Data"]),
        "month": str(r_row["Mês Referência"]),
        "category": str(r_row["Origem"]),
        "source": "Receita",
        "quemRecebeu": str(r_row["Quem Recebeu"]),
        "isPaid": True,
        "paidDate": "",
        "isFixed": False,
    })

for mes_ref in meses_ordenados:
    ano_m, num_m = mes_ref.split("-")
    for rf in receitas_fixas:
        if not rf.get("ativo", True):
            continue
        ja_tem_r = (
            not df_receitas.empty
            and (
                (df_receitas["Mês Referência"] == mes_ref)
                & (df_receitas["Descrição"] == rf["descricao"])
                & (df_receitas["Quem Recebeu"] == rf["quem_recebeu"])
            ).any()
        )
        if not ja_tem_r:
            tx_payload.append({
                "type": "income",
                "amount": float(rf["valor"]),
                "desc": str(rf["descricao"]),
                "date": f"{int(rf.get('dia_mes', 5)):02d}/{num_m}/{ano_m}",
                "month": mes_ref,
                "category": str(rf.get("origem", "Salário")),
                "source": "Receita Fixa",
                "quemRecebeu": str(rf["quem_recebeu"]),
                "isPaid": True,
                "paidDate": "",
                "isFixed": True,
            })

cards_payload = []
for chave_c, c_dados in cartoes.items():
    nome_low = str(c_dados.get("nome", "")).lower()
    grad = next((g for k, g in GRADIENTES_CARTAO.items() if k in nome_low), GRADIENTES_CARTAO["itau"])
    net = "visa" if ("sicredi" in nome_low or "mercado pago" in nome_low or "visa" in nome_low) else "mastercard"
    cards_payload.append({
        "id": chave_c,
        "name": c_dados.get("nome", "Cartão"),
        "holder": c_dados.get("titular", "Natália"),
        "label": rotulo_cartao(c_dados),
        "limit": float(c_dados.get("limite", 0.0) or 0.0),
        "closingDay": c_dados.get("fechamento", 20),
        "dueDay": c_dados.get("vencimento", 28),
        "nextMonth": bool(c_dados.get("vence_mes_seguinte", False)),
        "gradient": grad,
        "network": net,
    })

payload = {
    "initialTab": aba_inicial,
    "initialMonth": mes_inicial,
    "couplePhotoB64": carregar_foto_casal_b64(),
    "months": meses_ordenados,
    "categories": CATEGORIAS_PADRAO,
    "incomeTypes": ENTRADAS_PADRAO,
    "cards": cards_payload,
    "transactions": tx_payload,
    "recurring": recorrentes,
    "fixedIncomes": receitas_fixas,
    "paidFixedByMonth": pagos_mes,
    "goals": metas,
    "totalSavedGoals": sum(float(m.get("guardado", 0.0)) for m in metas),
}

html_renderizado = DUOFIN_HTML_TEMPLATE.replace("__INITIAL_DATA_JSON__", json.dumps(payload, ensure_ascii=False))
components.html(html_renderizado, height=760, scrolling=False)