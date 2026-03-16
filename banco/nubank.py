import random

# Função 1: Gerar clientes
def gerar_clientes():
    c = random.randint(0, 100000)  # Quantidade de clientes
    clientes = []
    for _ in range(c):
        t = random.randint(0, 1000)  # Quantidade de transações do cliente
        lista_cliente = gerar_transacoes(t)
        clientes.append(lista_cliente)
    return clientes

# Função 2: Gerar transações de um cliente
def gerar_transacoes(t):
    lista_transacoes = []
    for _ in range(t):
        v = round(random.uniform(0.00, 20000.00), 2)  # Valor da transação
        lista_transacoes.append(v)
    return lista_transacoes

# Função 3: Analisar transações
def analisar_transacoes(clientes):
    analise_clientes = []  # Lista para armazenar transações válidas de cada cliente
    for idx, lista_cliente in enumerate(clientes):
        transacoes_validas = []
        contador = 0
        for transacao in lista_cliente:
            contador += 1
            if transacao <= 0:
                continue  # Ignorar transações zero ou negativas
            if transacao > 10000:
                print(f"Fraude detectada no cliente {idx+1}! Sistema interrompido por segurança. Valor encontrado: R$ {transacao}")
                break  # Para totalmente a análise do cliente
            transacoes_validas.append(transacao)
        analise_clientes.append((contador, transacoes_validas))
    return analise_clientes

# Função 4: Imprimir transações
def imprimir_transacoes(analise_clientes):
    for idx, (contador, transacoes) in enumerate(analise_clientes):
        print(f"\nCliente {idx+1}:")
        print(f"Número de transações analisadas: {contador}")
        print(f"Transações válidas: {transacoes}")

# Função principal
def main():
    clientes = gerar_clientes()
    analise_clientes = analisar_transacoes(clientes)
    imprimir_transacoes(analise_clientes)

main()