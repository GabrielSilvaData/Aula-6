#Calcula a media - 1 Aluno
# n1 = float (input('Nota 1:'))
# n2 = float (input('Nota 2:'))
# media = (n1 + n2) / 2
# print(media)

#Estrutura de Repetição (For)
qtd = int(input('Quer contar até quanto?'))
for num in range(qtd):
    print(num, end=" ")#imprime na mesma linha


for u in range(3):
    print (f'\Rodada {u+1}')
    num1 = int(input('Informe o número:'))
    num2 = int(input('Informe o segundo número:'))
    soma = num1 + num2
    print(f'O total é:{soma}')

#Variável Acumulafora
soma = 0
for v in range(5):
    venda = float (input('Informe o valor: '))
    if venda > 100:
        # soma = soma + venda
        soma += venda
        print (f'Valor R$ {venda} somado')
    else:
        print('Valor não computado')
    
    print(f'\nTotal de R$ {soma}')



