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
    "nubank_natalia": {"nome": "Nubank", "titular": "Natália", "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "latam_natalia": {"nome": "Latam", "titular": "Natália", "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "mercado_pago_natalia": {"nome": "Mercado Pago", "titular": "Natália", "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "sicredi_natalia": {"nome": "Sicredi", "titular": "Natália", "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "debito_pix_natalia": {"nome": "Débito| Pix", "titular": "Natália", "fechamento": 31, "vencimento": 1, "vence_mes_seguinte": False},
    "pao_de_acucar_karen": {"nome": "Pão de Açucar", "titular": "Karen", "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "carrefour_karen": {"nome": "Carrefour", "titular": "Karen", "fechamento": 20, "vencimento": 28, "vence_mes_seguinte": False},
    "debito_pix_karen": {"nome": "Débito| Pix", "titular": "Karen", "fechamento": 31, "vencimento": 1, "vence_mes_seguinte": False},
}

COLUNAS_DESPESAS = [
    "Data Compra", "Data Referência", "Mês Referência", "Pagador", "Divisão",
    "Parte Natália", "Parte Karen", "Meio Pagamento", "Parcela", "Descrição",
    "Categoria", "Valor",
]

COLUNAS_RECEITAS = [
    "Data", "Mês Referência", "Quem Recebeu", "Origem", "Descrição", "Valor",
]

GRADIENTES_CARTAO = {
    "nubank": "linear-gradient(135deg, #9D34DA 0%, #820AD1 50%, #58068F 100%)",
    "sicredi": "linear-gradient(135deg, #2E8B46 0%, #1F7A36 52%, #135224 100%)",
    "mercado pago": "linear-gradient(135deg, #272E36 0%, #1E242B 55%, #12161B 100%)",
    "latam": "linear-gradient(135deg, #B50049 0%, #630026 52%, #12040A 100%)",
    "pao de acucar": "linear-gradient(135deg, #133617 0%, #0B240E 55%, #041005 100%)",
    "pão de açucar": "linear-gradient(135deg, #133617 0%, #0B240E 55%, #041005 100%)",
    "carrefour": "linear-gradient(135deg, #12B2D1 0%, #0099B8 52%, #006E85 100%)",
    "itau": "linear-gradient(135deg, #EC7000 0%, #003399 100%)",
}

st.set_page_config(page_title="DuoFin — Natália & Karen", page_icon="💠", layout="wide")

st.markdown(
    """
    <style>
        .block-container {
            padding-top: 0.4rem !important;
            padding-bottom: 0.4rem !important;
            padding-left: 0.4rem !important;
            padding-right: 0.4rem !important;
            max-width: 100% !important;
        }
        header[data-testid="stHeader"] {
            height: 2.2rem !important;
            min-height: 2.2rem !important;
        }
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


def normalizar_meio(meio: str) -> str:
    if not isinstance(meio, str) or not meio.strip():
        return "Não informado"
    t = re.sub(r"\s*\(Eu\)\s*", " ", meio.strip()).strip()
    t = re.sub(r"(\([^)]+\))\s*\1", r"\1", t).strip()
    return re.sub(r"\s{2,}", " ", t)


def rotulo_cartao(c: dict) -> str:
    nome = normalizar_meio(str(c.get("nome", "")))
    tit = str(c.get("titular", "")).strip()
    if tit and f"({tit.lower()})" not in nome.lower():
        return normalizar_meio(f"{nome} ({tit})")
    return nome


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

    df_d["Meio Pagamento"] = df_d["Meio Pagamento"].apply(normalizar_meio)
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
    if google_sheets_disponivel():
        salvar_dados_sheets(df_d_limpo, df_r, COLUNAS_DESPESAS, COLUNAS_RECEITAS)
    with pd.ExcelWriter(ARQUIVO_EXCEL, engine="openpyxl") as writer:
        df_d_limpo[COLUNAS_DESPESAS].to_excel(writer, sheet_name="Despesas", index=False)
        df_r[COLUNAS_RECEITAS].to_excel(writer, sheet_name="Receitas", index=False)


cartoes = carregar_json(ARQUIVO_CARTOES, CARTOES_INICIAIS)
metas = carregar_json(ARQUIVO_METAS, [])
recorrentes = carregar_json(ARQUIVO_RECORRENTES, [])
receitas_fixas = carregar_json(ARQUIVO_RECEITAS_FIXAS, [])
df_despesas, df_receitas = carregar_dados()

hoje_mes = datetime.today().strftime("%Y-%m")
meses_set = set(df_despesas["Mês Referência"].dropna().astype(str)) | set(df_receitas["Mês Referência"].dropna().astype(str))
meses_set.add(hoje_mes)
meses_ordenados = sorted(meses_set, reverse=True)

tx_payload = []
for idx_row, row in df_despesas.iterrows():
    tx_payload.append({
        "rowIndex": int(idx_row),
        "type": "expense",
        "amount": float(row["Valor"]),
        "desc": str(row["Descrição"]),
        "date": str(row["Data Referência"]),
        "month": str(row["Mês Referência"]),
        "category": str(row["Categoria"]),
        "source": str(row["Meio Pagamento"]),
        "divisao": str(row["Divisão"]),
        "pagador": str(row["Pagador"]),
        "parteNatalia": float(row["Parte Natália"]),
        "parteKaren": float(row["Parte Karen"]),
        "parcela": str(row["Parcela"]),
        "isFixed": False,
    })

for mes_ref in meses_ordenados:
    ano_m, num_m = mes_ref.split("-")
    for rec in recorrentes:
        if not rec.get("ativo", True):
            continue
        meio_r = normalizar_meio(rec["meio"])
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
                "isFixed": True,
            })

for _, r_row in df_receitas.iterrows():
    tx_payload.append({
        "type": "income",
        "amount": float(r_row["Valor"]),
        "desc": str(r_row["Descrição"]),
        "date": str(r_row["Data"]),
        "month": str(r_row["Mês Referência"]),
        "category": str(r_row["Origem"]),
        "source": "Receita",
        "quemRecebeu": str(r_row["Quem Recebeu"]),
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
                "isFixed": True,
            })

cards_payload = []
for chave_c, c_dados in cartoes.items():
    nome_low = str(c_dados.get("nome", "")).lower()
    grad = next((g for k, g in GRADIENTES_CARTAO.items() if k in nome_low), GRADIENTES_CARTAO["nubank"])
    net = "visa" if ("sicredi" in nome_low or "mercado pago" in nome_low or "visa" in nome_low) else "mastercard"
    cards_payload.append({
        "id": chave_c,
        "name": c_dados.get("nome", "Cartão"),
        "holder": c_dados.get("titular", "Natália"),
        "label": rotulo_cartao(c_dados),
        "closingDay": c_dados.get("fechamento", 20),
        "dueDay": c_dados.get("vencimento", 28),
        "gradient": grad,
        "network": net,
    })

payload = {
    "couplePhotoB64": carregar_foto_casal_b64(),
    "months": meses_ordenados,
    "categories": CATEGORIAS_PADRAO,
    "incomeTypes": ENTRADAS_PADRAO,
    "cards": cards_payload,
    "transactions": tx_payload,
    "recurring": recorrentes,
    "fixedIncomes": receitas_fixas,
    "goals": metas,
    "totalSavedGoals": sum(float(m.get("guardado", 0.0)) for m in metas),
}

html_renderizado = DUOFIN_HTML_TEMPLATE.replace("__INITIAL_DATA_JSON__", json.dumps(payload, ensure_ascii=False))
evento = components.html(html_renderizado, height=840, scrolling=False)

if isinstance(evento, dict):
    acao = evento.get("action")
    if acao == "add_transaction":
        valor_total = float(evento["amount"])
        parcelas = max(1, int(evento.get("installments", 1)))
        dt = datetime.strptime(evento["date"], "%Y-%m-%d")
        is_fixed = bool(evento.get("isFixed", False))

        if evento["tx_type"] == "expense":
            if is_fixed:
                recorrentes.append({
                    "descricao": evento["desc"],
                    "categoria": evento["category"],
                    "valor": valor_total,
                    "pagador": evento["paidBy"],
                    "divisao": evento["division"],
                    "meio": normalizar_meio(evento["source"]),
                    "dia_mes": int(dt.day),
                    "ativo": True,
                })
                salvar_json(ARQUIVO_RECORRENTES, recorrentes)
            else:
                p_nat, p_kar = calcular_partes(round(valor_total / parcelas, 2), evento["division"])
                nova = pd.DataFrame([{
                    "Data Compra": dt.strftime("%d/%m/%Y"),
                    "Data Referência": dt.strftime("%d/%m/%Y"),
                    "Mês Referência": dt.strftime("%Y-%m"),
                    "Pagador": evento["paidBy"],
                    "Divisão": evento["division"],
                    "Parte Natália": p_nat,
                    "Parte Karen": p_kar,
                    "Meio Pagamento": normalizar_meio(evento["source"]),
                    "Parcela": f"1/{parcelas}",
                    "Descrição": evento["desc"],
                    "Categoria": evento["category"],
                    "Valor": round(valor_total / parcelas, 2),
                }])
                salvar_dados(pd.concat([df_despesas, nova], ignore_index=True), df_receitas)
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
                salvar_dados(df_despesas, pd.concat([df_receitas, nova_r], ignore_index=True))
        st.rerun()

    elif acao == "delete_expense_row":
        idx_del = int(evento["rowIndex"])
        if 0 <= idx_del < len(df_despesas):
            salvar_dados(df_despesas.drop(index=idx_del).reset_index(drop=True), df_receitas)
            st.rerun()

    elif acao == "delete_fixed_income":
        idx_fi = int(evento["idx"])
        if 0 <= idx_fi < len(receitas_fixas):
            receitas_fixas.pop(idx_fi)
            salvar_json(ARQUIVO_RECEITAS_FIXAS, receitas_fixas)
            st.rerun()

    elif acao == "delete_fixed_expense":
        idx_fe = int(evento["idx"])
        if 0 <= idx_fe < len(recorrentes):
            recorrentes.pop(idx_fe)
            salvar_json(ARQUIVO_RECORRENTES, recorrentes)
            st.rerun()

    elif acao == "create_goal":
        if evento.get("name"):
            metas.append({
                "nome": evento["name"],
                "alvo": float(evento["target"]),
                "guardado": float(evento["current"]),
            })
            salvar_json(ARQUIVO_METAS, metas)
            st.rerun()

    elif acao == "contribute_goal":
        g_idx = int(evento["goalIdx"])
        val_ap = float(evento["amount"])
        if 0 <= g_idx < len(metas) and val_ap > 0:
            metas[g_idx]["guardado"] = round(float(metas[g_idx].get("guardado", 0.0)) + val_ap, 2)
            salvar_json(ARQUIVO_METAS, metas)
            st.rerun()