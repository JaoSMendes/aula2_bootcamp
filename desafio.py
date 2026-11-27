try:
    palavra = str(input('Digite uma palavra: '))

    if palavra == palavra[::-1]:
        print('Temos palindormo')
    elif palavra != palavra[::-1]:
        print('Nao temos palindormo')
except (ValueError, KeyboardInterrupt, ZeroDivisionError, TypeError):
    print ('Parece que voce digitou algo errado')