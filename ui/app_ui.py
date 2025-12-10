import streamlit as st
import requests
import pandas as pd #Gerencia os gráficos do Streamlit

# --- Configurações da Página ---
st.set_page_config(
    page_title ="Controle Financeiro MVP",
    page_icon = "💰",
    layout="centered"
)

# --- Definição do endereço do nosso Backend FastAPI ---
API_URL = "http://127.0.0.1:8000/chat/"

# --- Gerenciamento de Memória ---
# Se a lista de mensagens não existir na memória, cria uma vazia.
if "messages" not in st.session_state:
    st.session_state.messages = []
# --- Renderização do Histórico ---
# st.chat_input cria a caixa de texto na parte inferior
if prompt := st.chat_input("Ex: Gastei 50 reais no almoço"):

    #1. Mostra a menssagem do usuário na tela imediatamente
    st.chat_message("user").markdown(prompt)
    # Salva na memória
    st.session_state.messages.append({"role": "user", "content":prompt})

# 2. Envia para o Backend (FastAPI)
    try:
        with st.spinner("Processando..."):
            # Faz a requisição POST enviando o JSON
            response = requests.post(API_URL, json={"texto": prompt})
        
        # 3. Processa a resposta
        if response.status_code == 200:
            data = response.json()
            
            # Formata uma resposta bonitinha
            resposta_bot = (
                f"✅ **Anotado!**\n\n"
                f"📌 **Categoria:** {data['categoria']}\n"
                f"💲 **Valor:** R$ {data['valor']:.2f}\n"
                f"📅 **Data:** {data['data']}"
            )
        else:
            # Se o backend devolver erro (ex: valor zero)
            error_detail = response.json().get('detail', 'Erro desconhecido')
            resposta_bot = f"⚠️ **Ops:** {error_detail}"

    except requests.exceptions.ConnectionError:
        resposta_bot = "❌ **Erro:** Não consegui conectar ao servidor. O FastAPI está rodando?"

    # 4. Mostra a resposta do Assistente
    with st.chat_message("assistant"):
        st.markdown(resposta_bot)
    
    # Salva resposta na memória
    st.session_state.messages.append({"role": "assistant", "content": resposta_bot})