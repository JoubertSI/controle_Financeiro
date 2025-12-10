from app.services.nlp_service import NLPService

service = NLPService()

# Casos de Teste (Inputs variados para estressar a lógica)
frases = [
    "Gastei R$ 50,00 na padaria",       # Caso ideal
    "uber de 25.90",                    # Sem R$, com ponto
    "paguei 100 reais de internet",     # Valor inteiro, categoria Contas
    "comprei remédio",                  # Sem valor
    "gastei mil reais"                  # Valor por extenso (Vai falhar propositalmente, pois nosso regex não cobre isso ainda)
]

print("--- Iniciando Teste de Processamento de Sinais (NLP) ---")

for frase in frases:
    resultado = service.interpretar_mensagem(frase)
    print(f"\n📥 Entrada: '{frase}'")
    print(f"📤 Saída:   Valor: {resultado['valor']} | Categoria: {resultado['categoria']}")
    
    if resultado['valor'] == 0.0 and "mil" not in frase:
        print("⚠️ ALERTA: Valor não detectado!")