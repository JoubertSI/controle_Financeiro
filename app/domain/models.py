from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

#Base: É a classe mãe de todos os nossos modelos
#Ela gerencia o catálogo de tabelas para SQLAlchemy
Base = declarative_base()


class Transacao(Base):
    # __tablename__: Nome real da tabela que será criada no banco SQLite
    __tablename__ = "transacoes"

    # Definicao das Colunas (os "pinos" do nosso componente)
    id = Column(Integer, primary_key=True, index = True)
    descricao = Column(String, nullable=False)
    valor = Column(Float, nullable=False)
    categoria = Column(String, nullable="Outros")
    data = Column(DateTime, default=datetime.utcnow)

    # Representação em string da classe (útil para depuração)
    def __repr__(self):
        return f"<Transacao(id={self.id}, descricao='{self.descricao}', valor={self.valor}>"