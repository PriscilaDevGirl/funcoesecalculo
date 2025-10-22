from datetime import datetime

# 1 - Função para calcular gorjeta
def calcular_gorjeta(valor_conta: float, porcentagem_gorjeta: float) -> float:
    """
    Calcula o valor da gorjeta com base na porcentagem desejada.
    """
    gorjeta = valor_conta * (porcentagem_gorjeta / 100)
    return round(gorjeta, 2)


# Exemplo de uso:
print("===== CALCULADORA DE GORJETA =====")
valor_conta = float(input("Digite o valor total da conta (R$): "))
porcentagem = float(input("Digite a porcentagem da gorjeta (%): "))
gorjeta = calcular_gorjeta(valor_conta, porcentagem)
print(f"Valor da gorjeta: R$ {gorjeta:.2f}\n")



# 2 - Verificador de Palíndromo
def verificar_palindromo(texto: str) -> str:
    """
    Verifica se uma palavra ou frase é um palíndromo.
    """
    texto_limpo = ''.join(c.lower() for c in texto if c.isalnum())
    return "Sim" if texto_limpo == texto_limpo[::-1] else "Não"


# Exemplo de uso:
print("===== VERIFICADOR DE PALÍNDROMO =====")
frase = input("Digite uma palavra ou frase: ")
resultado = verificar_palindromo(frase)
print(f"É palíndromo? {resultado}\n")



# 3 - Calculadora de Desconto
print("===== CALCULADORA DE DESCONTO =====")
preco_original = float(input("Digite o preço original do produto (R$): "))
percentual_desconto = float(input("Digite a porcentagem de desconto (%): "))

valor_desconto = preco_original * (percentual_desconto / 100)
preco_final = round(preco_original - valor_desconto, 2)

print(f"Valor do desconto: R$ {valor_desconto:.2f}")
print(f"Preço final do produto: R$ {preco_final:.2f}\n")



# 4 - Cálculo de dias de vida
print("===== CALCULADORA DE DIAS DE VIDA =====")
data_nascimento = input("Digite sua data de nascimento (dd/mm/aaaa): ")

# Converte para formato de data
data_nasc = datetime.strptime(data_nascimento, "%d/%m/%Y")
data_atual = datetime.now()
dias_vividos = (data_atual - data_nasc).days

print(f"Você está vivo há {dias_vividos} dias! 🕒")
