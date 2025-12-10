from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.domain import models, schemas
from app.services.nlp_service import NLPService
from app.repository.database import engine, get_db, init_db

# 1. Bootstrapping: Cria o arquivo financeiro.db se ele não existir
init_db()

# 2. Inicializa a aplicação API
app = FastAPI(title="Controle Financeiro MVP")

# 3. Instancia nosso serviço de inteligência
nlp = NLPService()

# Rota POST: Onde a informação é criada
# response_model: Garante que a resposta siga o formato do nosso Schema (filtra dados sensíveis)
@app.post("/chat/", response_model=schemas.TransacaoResponse)
def conversar(mensagem: schemas.MensagemUsuario, db: Session = Depends(get_db)):
    """
    Simula uma conversa. O usuário manda texto, o sistema processa e salva.
    """
    
    # Passo A: Usar o NLP para entender o texto
    print(f"Recebi: {mensagem.texto}") # Log simples
    dados_processados = nlp.interpretar_mensagem(mensagem.texto)
    
    # Validação simples: Se não achou dinheiro, rejeita.
    if dados_processados['valor'] == 0.0:
        raise HTTPException(status_code=400, detail="Não entendi o valor. Tente digitar 'R$ 50'.")

    # Passo B: Transformar Dicionário em Modelo de Banco (SQLAlchemy)
    # **dados_processados desempacota o dicionário direto nos argumentos
    nova_transacao = models.Transacao(**dados_processados)
    
    # Passo C: Persistência (Inserir no Banco)
    db.add(nova_transacao)  # Adiciona na memória da sessão
    db.commit()             # Confirma a gravação no disco (Efetiva a transação)
    db.refresh(nova_transacao) # Recarrega o objeto com dados do banco (como o ID gerado)
    
    return nova_transacao