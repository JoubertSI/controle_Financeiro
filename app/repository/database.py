from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.domain.models import Base

# Caminho físico do banco. 
# "sqlite:///" indica que é um arquivo local. "./" é a pasta atual.
DATABASE_URL = "sqlite:///./financeiro.db"

# Engine: O motor que traduz Python para SQL.
# connect_args={"check_same_thread": False}: Necessário apenas para SQLite, 
# permite que várias threads (requisições) acessem o arquivo sem travar.
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# SessionLocal: Nossa fábrica de sessões. 
# Cada vez que um usuário chamar a API, criaremos uma nova sessão a partir daqui.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Função para criar as tabelas no banco (Bootstrapping)
def init_db():
    # Lê todos os modelos que herdam de 'Base' e cria as tabelas se não existirem.
    Base.metadata.create_all(bind=engine)

# Dependency Injection (Injeção de Dependência)
# Isso é crucial. É uma função que entrega o banco de dados para quem pede,
# e garante que ele seja FECHADO depois, mesmo se der erro.
def get_db():
    db = SessionLocal()
    try:
        yield db  # Entrega o banco para a função usar
    finally:
        db.close() # Garante o fechamento da conexão (Cleanup)