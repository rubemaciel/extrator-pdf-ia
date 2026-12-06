from typing import Literal, Optional
from pydantic import BaseModel, Field


class DocumentoExtraido(BaseModel):
    emitente: Optional[str] = Field(
        None,
        description=(
            "Nome da empresa, órgão público ou prestador de serviço que emitiu o documento. "
            "Procure tanto no cabeçalho quanto no rodapé, assinatura ou contatos do texto."
        ),
    )
    documento_fiscal: Optional[str] = Field(
        None,
        description=(
            "Apenas o número do CNPJ (00.000.000/0000-00) ou CPF (000.000.000-00) do emitente. "
            "NÃO coloque títulos como 'Nota Fiscal', 'Fatura' ou número de pedido aqui; se não houver CNPJ/CPF, retorne null."
        ),
    )
    data_emissao: Optional[str] = Field(
        None, description="Data de emissão no formato DD/MM/AAAA"
    )
    valor_total: Optional[float] = Field(
        None, description="Valor total numérico (ex: 1250.50), sem R$ ou pontos de milhar"
    )
    categoria: Literal[
        "Serviços", "Produtos", "Aluguel/Imóveis", "Impostos/Taxas", "Outros"
    ] = Field(
        "Outros", description="Categoria que melhor classifica o documento"
    )
    resumo: str = Field(
        ..., description="Resumo curto em 1 frase do que se trata o documento"
    )