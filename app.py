from io import BytesIO
import pandas as pd
import streamlit as st
from extractor import extrair_dados_pdf

st.set_page_config(page_title="Extrator de PDFs para Excel", layout="wide")
st.title("Extrator Inteligente de PDFs para Excel")
st.caption("Processamento local com Ollama (Qwen 2.5) + Exportação automática para .xlsx")

modelo = st.sidebar.text_input("Modelo Ollama", value="qwen2.5:7b")

arquivos = st.file_uploader(
    "Arraste ou selecione um ou mais PDFs",
    type=["pdf"],
    accept_multiple_files=True,
)

if "resultados" not in st.session_state:
    st.session_state.resultados = None

if arquivos and st.button("Processar documentos", type="primary"):
    linhas = []
    barra = st.progress(0)

    for i, arquivo in enumerate(arquivos):
        try:
            dados = extrair_dados_pdf(arquivo, modelo=modelo)
            dados["arquivo"] = arquivo.name
            dados["status"] = "OK"
            linhas.append(dados)
        except Exception as erro:
            linhas.append({
                "arquivo": arquivo.name,
                "status": f"Erro: {erro}",
                "emitente": None,
                "documento_fiscal": None,
                "data_emissao": None,
                "valor_total": None,
                "categoria": "Outros",
                "resumo": "",
            })
        barra.progress((i + 1) / len(arquivos))

    st.session_state.resultados = pd.DataFrame(linhas)


def gerar_excel(df: pd.DataFrame) -> bytes:
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Extraidos")
        aba = writer.sheets["Extraidos"]
        for coluna in aba.columns:
            tamanho = max(len(str(celula.value or "")) for celula in coluna)
            aba.column_dimensions[coluna[0].column_letter].width = min(tamanho + 4, 50)
    return buffer.getvalue()


if st.session_state.resultados is not None:
    df_final = st.session_state.resultados
    st.subheader("Dados Extraídos")
    st.dataframe(df_final, use_container_width=True)

    st.download_button(
        label="Baixar planilha Excel (.xlsx)",
        data=gerar_excel(df_final),
        file_name="documentos_extraidos.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    )