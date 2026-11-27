try:
    a = int(input('Numerador: '))
    b = int(input('Denominador: '))
    r = a / b
except (ValueError, TypeError):
    print('Tivemos problema com o tipo de dado digitado ')
except ZeroDivisionError:
    print ('Nao e possivel dividir por zero')
else:
    print(f'O resultado deu {r} ')
finally:
    print('Volte sempre! ')