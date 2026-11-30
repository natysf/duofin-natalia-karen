import json
import gspread
from google.oauth2.service_account import Credentials
import pandas as pd
import streamlit as st

SCOPES = [
    "https://www.googleapis.com/auth/spreadsheets",
    "https://www.googleapis.com/auth/drive",
]


def google_sheets_disponivel() -> bool:
    try:
        return "gcp_service_account" in st.secrets and bool(str(st.secrets.get("SPREADSHEET_ID", "")).strip())
    except Exception:
        return False


@st.cache_resource
def _obter_planilha():
    creds_info = dict(st.secrets["gcp_service_account"])
    spreadsheet_id = str(st.secrets["SPREADSHEET_ID"]).strip()
    creds = Credentials.from_service_account_info(creds_info, scopes=SCOPES)
    cliente = gspread.authorize(creds)
    return cliente.open_by_key(spreadsheet_id)


def _obter_ou_criar_aba(planilha, titulo: str, colunas: list[str]):
    try:
        aba = planilha.worksheet(titulo)
    except gspread.WorksheetNotFound:
        aba = planilha.add_worksheet(title=titulo, rows=300, cols=max(len(colunas), 12))
        aba.append_row(colunas)
        return aba

    valores = aba.get_all_values()
    if not valores:
        aba.append_row(colunas)
    return aba


@st.cache_data(ttl=120, show_spinner=False)
def carregar_dados_sheets(colunas_despesas: tuple[str, ...], colunas_receitas: tuple[str, ...]):
    cols_d = list(colunas_despesas)
    cols_r = list(colunas_receitas)

    planilha = _obter_planilha()
    aba_d = _obter_ou_criar_aba(planilha, "Despesas", cols_d)
    aba_r = _obter_ou_criar_aba(planilha, "Receitas", cols_r)

    dados_d = aba_d.get_all_records()
    dados_r = aba_r.get_all_records()

    df_d = pd.DataFrame(dados_d) if dados_d else pd.DataFrame(columns=cols_d)
    df_r = pd.DataFrame(dados_r) if dados_r else pd.DataFrame(columns=cols_r)

    for col in cols_d:
        if col not in df_d.columns:
            df_d[col] = 0.0 if col in ("Parte Natália", "Parte Karen", "Valor") else ""
    for col in cols_r:
        if col not in df_r.columns:
            df_r[col] = 0.0 if col == "Valor" else ""

    return df_d[cols_d], df_r[cols_r]


def salvar_dados_sheets(
    df_despesas: pd.DataFrame,
    df_receitas: pd.DataFrame,
    colunas_despesas: list[str],
    colunas_receitas: list[str],
):
    planilha = _obter_planilha()
    aba_d = _obter_ou_criar_aba(planilha, "Despesas", colunas_despesas)
    aba_r = _obter_ou_criar_aba(planilha, "Receitas", colunas_receitas)

    df_d_prep = df_despesas[colunas_despesas].fillna("").copy()
    df_r_prep = df_receitas[colunas_receitas].fillna("").copy()

    linhas_d = [colunas_despesas] + df_d_prep.astype(str).values.tolist()
    linhas_r = [colunas_receitas] + df_r_prep.astype(str).values.tolist()

    aba_d.clear()
    aba_d.update(linhas_d, value_input_option="USER_ENTERED")

    aba_r.clear()
    aba_r.update(linhas_r, value_input_option="USER_ENTERED")

    carregar_dados_sheets.clear()


@st.cache_data(ttl=120, show_spinner=False)
def carregar_todas_configs_sheets() -> dict:
    planilha = _obter_planilha()
    aba_cfg = _obter_ou_criar_aba(planilha, "Configuracoes", ["chave", "json_dados"])
    registros = aba_cfg.get_all_records()
    resultado = {}
    for reg in registros:
        chave = str(reg.get("chave", "")).strip()
        bruto = str(reg.get("json_dados", "")).strip()
        if chave and bruto:
            try:
                resultado[chave] = json.loads(bruto)
            except json.JSONDecodeError:
                pass
    return resultado


def carregar_config_sheets(chave_config: str, padrao):
    todas = carregar_todas_configs_sheets()
    return todas.get(chave_config, padrao)


def salvar_config_sheets(chave_config: str, dados):
    planilha = _obter_planilha()
    aba_cfg = _obter_ou_criar_aba(planilha, "Configuracoes", ["chave", "json_dados"])
    registros = aba_cfg.get_all_records()

    mapa = {
        str(r.get("chave", "")).strip(): str(r.get("json_dados", ""))
        for r in registros
        if str(r.get("chave", "")).strip()
    }
    mapa[chave_config] = json.dumps(dados, ensure_ascii=False)

    linhas = [["chave", "json_dados"]] + [[k, v] for k, v in mapa.items()]
    aba_cfg.clear()
    aba_cfg.update(linhas, value_input_option="RAW")

    carregar_todas_configs_sheets.clear()