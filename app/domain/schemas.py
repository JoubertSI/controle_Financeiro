from pydantic import BaseModel
from datetime import datetime

# Entrada (input) schema

class MensagemUsuario(BaseModel):
    """
    Schema para receber apenas o texto do chat. 
    Ex: {"texto": "Gastei 50 no mercado}
    """
    texto: str

# Saída (output) schema

class TransacaoResponse(BaseModel):
    """
    Schema para devolver os dados estruturados para o Frontend/Ususario.
    """
    id: int
    descricao: str
    valor: float
    categoria: str
    data: datetime

    #Configuração interna (Config class)
    # Isso diz ao Pydantic: "Aceite objetos do SQLAlchemy e converta para JASON"
    # Sem isso, ele reclamaria que o objeto do banco não é um dicionário.
    class Config:
        from_attributes = True  
        
