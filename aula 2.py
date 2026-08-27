def valida_respostas(mensagem, validas):
   resposta = input(mensagem).upper()
   while resposta not in validas:
       print("Resposta inválida!")
       resposta = input(mensagem).upper()
   return resposta  

def calcular_percentual(categoria, indice):
    quant = 0
    quant_ganhar = 0

    for resposta in respostas:
        if resposta[indice] == categoria:
            quant += 1
            if resposta[3] == 'S':
                quant_ganhar += 1
    if quant == 0:
        return 0
    return (quant_ganhar / quant) * 100

def imprimir_resultado(categoria, indice, msg):
    print(f'{msg} {categoria}: ')
    percent = calcular_percentual(categoria, indice)
    print(f'Ganhar {percent}%')
    print(f'Perder {100 - percent}%')


coletando = True
respostas = []

while (coletando == True):
    print("Responda as perguntas a seguir: ")
    geracao = valida_respostas("Informe a geração (X,Y,Z): ", ['X', 'Y', 'Z'])
    sexo = valida_respostas("Informe o sexo (M, F): ", ['M', 'F'])
    pratica = valida_respostas("Pratico/Praticou futebol? (S/N): ", ['S', 'N'])    
    ganhar = valida_respostas("Brasil vai ganhar a copa? (S/N): ", ['S', 'N'])

    respostas.append([geracao, sexo, pratica, ganhar])

    coletando = valida_respostas("Deseja continuar (S/N)", ['S', 'N']) == "S"

imprimir_resultado("X", 0, "Geração")
imprimir_resultado("Y", 0, "Geração")
imprimir_resultado("Z", 0, "Geração")

imprimir_resultado("M", 1, "Sexo")
imprimir_resultado("F", 1, "Sexo")

imprimir_resultado("S", 2, "Pratica/Praticou futebol")
imprimir_resultado("N", 2, "Pratica/Praticou futebol")

'''
quant_geracao_x = 0
quant_geracao_x_ganhar = 0
quant_geracao_y = 0
quant_geracao_y_ganhar = 0
quant_geracao_z = 0
quant_geracao_z_ganhar = 0

for resposta in respostas:
    if resposta[0] == 'X':
        quant_geracao_x += 1
        if resposta[3] == 'S':
            quant_geracao_x_ganhar += 1
    if resposta[0] == 'Y':
        quant_geracao_y += 1
        if resposta[3] == 'S':
            quant_geracao_y_ganhar += 1
    if resposta[0] == 'Z':
        quant_geracao_z += 1
        if resposta[3] == 'S':
            quant_geracao_z_ganhar += 1


print("X: " + str(quant_geracao_x))
print("Y: " + str(quant_geracao_y))
print("Z: " + str(quant_geracao_z))

print("Geração X: ")

percent = (quant_geracao_x_ganhar / quant_geracao_x) * 100
print(f'Ganhar {percent}')
print(f'Perder {100 - percent}')

print("Geração Y: ")
print("Ganhar")
print("Perder")

print("Geração Z: ")
print("Ganhar")
print("Perder")
'''