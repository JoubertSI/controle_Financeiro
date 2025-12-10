from app.domain.models import Transacao
from app.domain.schemas import MensagemUsuario 

try:
    #Teste do Model
    t = Transacao(descricao="Teste", valor = 10.0)
    print(f"✅ Modelo SQLAlchemy carregado: {t}")

    #Teste do Schema
    msg = MensagemUsuario(texto="Olá, mundo!")
    print(f"✅ Schema Pydantic validado: {msg.texto}")

except Exception as e:
    print(f"❌ Erro: {e}")
    
