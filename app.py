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


def avancar_meses(ano: int, mes: int, qtd: int):
    total = (mes - 1) + qtd
    return ano + (total // 12), (total % 12) + 1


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


def gerar_parcelas_despesa(dt_compra: datetime, desc: str, cat: str, pagador: str, divisao: str, meio: str, valor_total: float, parcelas: int, cartoes_dict: dict):
    valor_parcela = round(valor_total / parcelas, 2)
    diff_centavos = round(valor_total - (valor_parcela * parcelas), 2)
    meio_limpo = normalizar_meio(meio)

    cartao_obj = None
    for c in cartoes_dict.values():
        if rotulo_cartao(c) == meio_limpo:
            cartao_obj = c
            break

    is_debito = "débito" in meio_limpo.lower() or "pix" in meio_limpo.lower()
    if cartao_obj and not is_debito:
        meses_fatura = 1 if dt_compra.day >= int(cartao_obj.get("fechamento", 20)) else 0
        if cartao_obj.get("vence_mes_seguinte", False):
            meses_fatura += 1
        ano_i, mes_i = avancar_meses(dt_compra.year, dt_compra.month, meses_fatura)
        dia_alvo = int(cartao_obj.get("vencimento", 28))
        data_base = montar_data_segura(ano_i, mes_i, dia_alvo)
    else:
        data_base = dt_compra
        dia_alvo = dt_compra.day

    linhas = []
    for i in range(parcelas):
        ano_p, mes_p = avancar_meses(data_base.year, data_base.month, i)
        dt_ref = montar_data_segura(ano_p, mes_p, dia_alvo)
        val_atual = round(valor_parcela + diff_centavos, 2) if i == 0 else valor_parcela
        p_nat, p_kar = calcular_partes(val_atual, divisao)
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
            df_d[col] = 0.0 if col in ("Parte Natália", "Parte Karen", "Valor") else ""
    for col in COLUNAS_RECEITAS:
        if col not in df_r.columns:
            df_r[col] = 0.0 if col == "Valor" else ""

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

aba_inicial = "dashboard"
mes_inicial = "all"

# Processa ações enviadas pela interface HTML (modal de transação, exclusão, metas)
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
                    novas_linhas = gerar_parcelas_despesa(
                        dt_compra=dt,
                        desc=evento["desc"],
                        cat=evento["category"],
                        pagador=evento["paidBy"],
                        divisao=evento["division"],
                        meio=evento["source"],
                        valor_total=valor_total,
                        parcelas=parcelas,
                        cartoes_dict=cartoes,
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

        elif acao == "delete_row":
            idx_del = int(evento["rowIndex"])
            if evento.get("tx_type") == "income":
                if 0 <= idx_del < len(df_receitas):
                    df_receitas = df_receitas.drop(index=idx_del).reset_index(drop=True)
                    salvar_dados(df_despesas, df_receitas)
            else:
                if 0 <= idx_del < len(df_despesas):
                    df_despesas = df_despesas.drop(index=idx_del).reset_index(drop=True)
                    salvar_dados(df_despesas, df_receitas)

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
                    "nome": evento["name"],
                    "alvo": float(evento["target"]),
                    "guardado": float(evento["current"]),
                })
                salvar_json(ARQUIVO_METAS, metas)

        elif acao == "contribute_goal":
            g_idx = int(evento["goalIdx"])
            val_ap = float(evento["amount"])
            if 0 <= g_idx < len(metas) and val_ap > 0:
                metas[g_idx]["guardado"] = round(float(metas[g_idx].get("guardado", 0.0)) + val_ap, 2)
                salvar_json(ARQUIVO_METAS, metas)

    except Exception as exc:
        st.error(f"Erro ao processar lançamento: {exc}")
    finally:
        st.query_params.clear()
        st.rerun()

# Monta janela de meses (passados, atual e próximos 12 meses para projeção)
hoje_dt = datetime.today()
hoje_mes = hoje_dt.strftime("%Y-%m")
meses_futuros = {f"{a:04d}-{m:02d}" for a, m in (avancar_meses(hoje_dt.year, hoje_dt.month, i) for i in range(0, 12))}
meses_set = (
    set(df_despesas["Mês Referência"].dropna().astype(str))
    | set(df_receitas["Mês Referência"].dropna().astype(str))
    | meses_futuros
)
meses_ordenados = sorted([m for m in meses_set if re.match(r"^\d{4}-\d{2}$", m)], reverse=True)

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

# Projeta despesas fixas em todos os meses (sem duplicar se já lançadas manualmente)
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
        "isFixed": False,
    })

# Projeta receitas fixas (salários) em todos os meses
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
    "goals": metas,
    "totalSavedGoals": sum(float(m.get("guardado", 0.0)) for m in metas),
}

html_renderizado = DUOFIN_HTML_TEMPLATE.replace("__INITIAL_DATA_JSON__", json.dumps(payload, ensure_ascii=False))
components.html(html_renderizado, height=760, scrolling=False)

with st.expander("Lançamento Rápido e Diagnóstico de Salvamento", expanded=False):
    st.caption(
        f"Armazenamento ativo: {'Google Sheets' if google_sheets_disponivel() else 'Excel local (' + ARQUIVO_EXCEL + ')'} "
        f"| Despesas: {len(df_despesas)} | Receitas: {len(df_receitas)}"
    )
    with st.form("form_rapido_duofin", clear_on_submit=True):
        tipo_r = st.selectbox("Tipo", ["Despesa", "Receita"])
        valor_r = st.number_input("Valor (R$)", min_value=0.01, step=1.0, format="%.2f")
        desc_r = st.text_input("Descrição")
        data_r = st.date_input("Data", value=datetime.today())
        cat_r = st.selectbox("Categoria / Origem", CATEGORIAS_PADRAO + ENTRADAS_PADRAO)
        meio_r = st.selectbox("Meio de Pagamento", [rotulo_cartao(c) for c in cartoes.values()])
        pag_r = st.selectbox("Pagador / Quem Recebeu", ["Natália", "Karen", "Casal"])
        div_r = st.selectbox("Divisão", ["Proporcional (60/40)", "Igual (50/50)", "Individual - Natália", "Individual - Karen"])
        parc_r = st.number_input("Parcelas", min_value=1, max_value=60, value=1)
        fixo_r = st.checkbox("Fixo mensal")
        enviado_r = st.form_submit_button("Salvar agora")

    if enviado_r and desc_r.strip() and valor_r > 0:
        dt_obj = datetime.combine(data_r, datetime.min.time())
        try:
            if tipo_r == "Despesa":
                if fixo_r:
                    recorrentes.append({
                        "descricao": desc_r.strip(),
                        "categoria": cat_r,
                        "valor": float(valor_r),
                        "pagador": pag_r,
                        "divisao": div_r,
                        "meio": normalizar_meio(meio_r),
                        "dia_mes": int(dt_obj.day),
                        "ativo": True,
                    })
                    salvar_json(ARQUIVO_RECORRENTES, recorrentes)
                else:
                    linhas_n = gerar_parcelas_despesa(
                        dt_compra=dt_obj,
                        desc=desc_r.strip(),
                        cat=cat_r,
                        pagador=pag_r,
                        divisao=div_r,
                        meio=meio_r,
                        valor_total=float(valor_r),
                        parcelas=int(parc_r),
                        cartoes_dict=cartoes,
                    )
                    df_despesas = pd.concat([df_despesas, pd.DataFrame(linhas_n)], ignore_index=True)
                    salvar_dados(df_despesas, df_receitas)
            else:
                quem_r = "Conjunto" if pag_r == "Casal" else pag_r
                if fixo_r:
                    receitas_fixas.append({
                        "descricao": desc_r.strip(),
                        "origem": cat_r,
                        "quem_recebeu": quem_r,
                        "valor": float(valor_r),
                        "dia_mes": int(dt_obj.day),
                        "ativo": True,
                    })
                    salvar_json(ARQUIVO_RECEITAS_FIXAS, receitas_fixas)
                else:
                    nova_rec = pd.DataFrame([{
                        "Data": dt_obj.strftime("%d/%m/%Y"),
                        "Mês Referência": dt_obj.strftime("%Y-%m"),
                        "Quem Recebeu": quem_r,
                        "Origem": cat_r,
                        "Descrição": desc_r.strip(),
                        "Valor": round(float(valor_r), 2),
                    }])
                    df_receitas = pd.concat([df_receitas, nova_rec], ignore_index=True)
                    salvar_dados(df_despesas, df_receitas)

            st.success("Salvo com sucesso! Atualizando...")
            st.rerun()
        except Exception as err:
            st.error(f"Falha ao salvar: {err}")