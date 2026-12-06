import pdfplumber
from openai import OpenAI
from schema import DocumentoExtraido

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
)


def ler_texto_pdf(arquivo_pdf) -> str:
    texto_paginas = []
    with pdfplumber.open(arquivo_pdf) as pdf:
        for pagina in pdf.pages:
            conteudo = pagina.extract_text()
            if conteudo:
                texto_paginas.append(conteudo)
    return "\n".join(texto_paginas).strip()


def extrair_dados_pdf(arquivo_pdf, modelo: str = "qwen2.5:7b") -> dict:
    texto = ler_texto_pdf(arquivo_pdf)
    if not texto:
        raise ValueError("Nenhum texto selecionável encontrado no PDF.")

    resposta = client.beta.chat.completions.parse(
        model=modelo,
        messages=[
            {
                "role": "system",
                "content": (
                    "Você é um especialista em extração de dados fiscais e financeiros. "
                    "Siga estas regras estritas:\n"
                    "1. documento_fiscal: extraia EXCLUSIVAMENTE números de CNPJ ou CPF. "
                    "Nunca coloque 'NFS-e', 'Fatura', 'Guia' ou títulos de documento neste campo; se não existir CNPJ ou CPF no texto, retorne null.\n"
                    "2. emitente: procure o nome da empresa, órgão ou prestador em todo o texto (início, meio ou assinatura/rodapé).\n"
                    "3. Nunca invente dados ausentes."
                ),
            },
            {
                "role": "user",
                "content": f"Extraia os dados estruturados do documento abaixo:\n\n{texto}",
            },
        ],
        response_format=DocumentoExtraido,
        temperature=0,
    )

    dados = resposta.choices[0].message.parsed
    return dados.model_dump()