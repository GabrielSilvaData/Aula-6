resposta = 'S'
soma = 0
while resposta != 'N':
    valor = float(input('Informe o valor:'))
    if valor >= 1000:
        desconto = (valor * 0.10)
        valor_desconto = valor - desconto
        print(f'O valor é: {valor_desconto}')
    else:
        print(f'O valor da venda é: {valor}')
        resposta = input('Quer continuar ? [S/N]').upper().strip()

