# Extrator Inteligente de PDFs para Excel (IA 100% Local)

https://github.com/user-attachments/assets/e33961c7-1292-4f43-8346-4a5842bb61f7

Automação que lê notas fiscais, faturas, boletos e orçamentos em PDF em lote, extrai os campos financeiros estruturados usando Inteligência Artificial local e exporta uma planilha Excel (`.xlsx`) pronta para análise.

## Problema Resolvido
Equipes financeiras, escritórios de contabilidade e pequenas empresas perdem horas digitando dados de PDFs manualmente em planilhas. Além disso, muitas empresas não podem enviar documentos fiscais confidenciais para APIs externas na nuvem por questões de privacidade e LGPD.

## Diferenciais da Solução
- **Privacidade Total (Zero Nuvem):** Todo o processamento roda localmente via **Ollama (`qwen2.5:7b`)**, sem envio de dados para servidores externos e sem custo por requisição.
- **Extração Estruturada e Validada:** Uso de **Pydantic** para garantir tipagem rigorosa (valores numéricos limpos, datas padronizadas, CNPJ/CPF isolados e categorização automática).
- **Processamento em Lote:** Upload simultâneo de múltiplos documentos com barra de progresso, tratamento de falhas por arquivo e download imediato em `.xlsx` com colunas autoajustadas.

## Tecnologias Utilizadas
- **Python 3**
- **Streamlit** (Interface web interativa)
- **Ollama + Qwen 2.5 (7B)** (LLM local com *Structured Outputs*)
- **Pydantic** (Validação de schema de dados)
- **pdfplumber** (Extração de texto de PDFs)
- **Pandas & OpenPyXL** (Manipulação de dados e geração da planilha Excel)

## Como Executar Localmente
1. Instale o [Ollama](https://ollama.com/) e baixe o modelo:
   ```bash
   ollama pull qwen2.5:7b
