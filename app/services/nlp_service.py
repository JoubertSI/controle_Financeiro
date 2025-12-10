import re
from datetime import datetime

class NLPService:
    def __init__(self):
        # Mapa de Categorias: Dicionário simples.
        # Chave = Categoria final. Valor = Lista de palavras que ativam essa categoria.
        self.categorias_map = {
            "Alimentação": ["mercado", "lanche", "restaurante", "pizza", "comida", "ifood", "almoço", "jantar", "padaria"],
            "Transporte": ["uber", "gasolina", "ônibus", "metro", "táxi", "combustível", "estacionamento"],
            "Lazer": ["cinema", "jogo", "livro", "netflix", "passeio", "viagem", "spotify"],
            "Saúde": ["farmácia", "médico", "remédio", "consulta", "exame"],
            "Contas": ["luz", "água", "internet", "aluguel", "boleto", "condomínio"]
        }

    def interpretar_mensagem(self, texto: str) -> dict:
        """
        Recebe uma frase (ex: 'Gastei 50 reais na padaria')
        Retorna um dicionário estruturado para o banco de dados.
        """
        texto_lower = texto.lower()
        
        # --- 1. Extração de Valor (O coração do Regex) ---
        # Explicando o padrão r'R\$?\s?(\d+([.,]\d{1,2})?)':
        # R\$?  -> Procura 'R$' ou 'R' (o ? diz que o $ é opcional)
        # \s?   -> Aceita um espaço opcional (R$ 50 ou R$50)
        # (\d+  -> Pega um ou mais dígitos (o valor principal)
        # ([.,]\d{1,2})?) -> Aceita opcionalmente centavos (ponto ou vírgula, seguidos de 1 ou 2 digitos)
        
        padrao_valor = r'R\$?\s?(\d+([.,]\d{1,2})?)'
        match_valor = re.search(padrao_valor, texto, re.IGNORECASE)
        
        # Fallback: Se não achar "R$", tenta achar apenas números soltos na frase
        if not match_valor:
            match_valor = re.search(r'(\d+([.,]\d{1,2})?)', texto)

        valor = 0.0
        if match_valor:
            # Normalização: O banco só entende ponto (50.50), não vírgula (50,50)
            # group(1) pega o número capturado pelo regex
            valor_str = match_valor.group(1).replace(',', '.')
            try:
                valor = float(valor_str)
            except ValueError:
                valor = 0.0 # Segurança caso a conversão falhe

        # --- 2. Categorização (Busca Linear) ---
        categoria_detectada = "Outros" # Valor default
        
        # Varre nosso dicionário. Se achar a palavra-chave, define a categoria e para.
        for categoria, keywords in self.categorias_map.items():
            # Verifica se alguma palavra-chave está contida no texto
            if any(word in texto_lower for word in keywords):
                categoria_detectada = categoria
                break
        
        # --- 3. Retorno Estruturado ---
        return {
            "descricao": texto, # No MVP, salvamos a frase original como descrição
            "valor": valor,
            "categoria": categoria_detectada,
            "data": datetime.now()
        }