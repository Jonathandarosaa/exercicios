def valida_respostas(mensagem, validas):
    resposta = input(mensagem).upper()
    while resposta not in validas:
        print("Resposta inválida!")
        resposta = input(mensagem).upper()
    return resposta

def contar_frequencia(categoria, indice, respostas):
    quant = 0
    for resposta in respostas:
        if resposta[indice] == categoria:
            quant += 1
    return quant

def obter_mais_utilizado(categorias, indice, respostas):
    mais_usado = None
    max_contagem = -1
    
    for cat in categorias:
        qtd = contar_frequencia(cat, indice, respostas)
        if qtd > max_contagem:
            max_contagem = qtd
            mais_usado = cat
            
    return mais_usado

def calcular_diferenca_porcentual_periodos(periodos, respostas):
    total = len(respostas)
    if total == 0:
        return 0

    contagens = [contar_frequencia(p, 1, respostas) for p in periodos]
    mais_usado = max(contagens)
    menos_usado = min(contagens)

    return ((mais_usado - menos_usado) / total) * 100

coletando = True
respostas = []

while coletando:
    print("\nResponda às perguntas a seguir:")
    elevador = valida_respostas("Informe o elevador mais utilizado (A, B, C): ", ['A', 'B', 'C'])
    periodo = valida_respostas("Informe o período de utilização (M, V, N): ", ['M', 'V', 'N'])

    respostas.append([elevador, periodo])

    coletando = valida_respostas("Deseja continuar? (S/N): ", ['S', 'N']) == "S"

if respostas:
    elevadores = ['A', 'B', 'C']
    periodos = ['M', 'V', 'N']

    # A. Qual o elevador mais utilizado
    elevador_mais_usado = obter_mais_utilizado(elevadores, 0, respostas)
    
    # B. Qual o período mais utilizado de todos
    periodo_mais_usado = obter_mais_utilizado(periodos, 1, respostas)
    
    # C. Qual a diferença porcentual entre o período mais usado e o menos usado
    dif_porcentual = calcular_diferenca_porcentual_periodos(periodos, respostas)

    print("\n--- RESULTADOS DA PESQUISA ---")
    print(f"A. Elevador mais utilizado: {elevador_mais_usado}")
    print(f"B. Período mais utilizado: {periodo_mais_usado}")
    print(f"C. Diferença porcentual entre o período mais usado e o menos usado: {dif_porcentual:.2f}%")
else:
    print("Nenhum dado foi registrado.")
