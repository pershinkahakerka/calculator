import time


def sum_result(num_1: int, num_2: int):
    print("Решаем...")
    time.sleep(1)
    print(f'Ваш ответ {num_1 + num_2}')
    time.sleep(2)
    start()
    
def sub_result(num_1: int, num_2: int):
    print("Решаем...")
    time.sleep(1)
    print(f'Ваш ответ {num_1 - num_2}')
    time.sleep(2)
    start()

def multi_result(num_1: int, num_2: int):
    print("Решаем...")
    time.sleep(1)
    print(f'Ваш ответ {num_1 * num_2}')
    time.sleep(2)
    start()

def divis_result(num_1: int, num_2: int):
    print("Решаем...")
    time.sleep(1)
    print(f'Ваш ответ {num_1 // num_2}')
    time.sleep(2)
    start()


def conti(answer):
    if answer == '1':
        number_1 = int(input('введите первую цифру '))
        number_2 = int(input('введите вторую цифру '))
        sum_result(number_1, number_2)
        
    elif answer == '2':
        number_1 = int(input('введите первую цифру '))
        number_2 = int(input('введите вторую цифру '))
        sub_result(number_1, number_2)
    
    elif answer == '3':
        number_1 = int(input('введите первую цифру '))
        number_2 = int(input('введите вторую цифру '))
        multi_result(number_1, number_2)
    
    elif answer == '4':
        number_1 = int(input('введите первую цифру '))
        number_2 = int(input('введите вторую цифру '))
        divis_result(number_1, number_2)


def start():
    conti(input('Что поделаем? \n 1-складывать \n 2-вычитать \n 3-умножать \n 4-делить \n'))



print('Калькулятор')
start()
