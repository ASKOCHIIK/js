"""
цикл -> while
"""

# a = 10
# while a > 9:  #True
#     print('hello world')


# while True:
#     print('Booster')

# while True:
#     name = input('Your name: ')
#     if name == 'Asan':
#         print('Udacha')
#         break #кесип таштоо же токтотуу

# name = input('Your name: ')
# while name == 'Asan':  #True
#     print('udacha')

# while True:
#     mix = input('ghjkf: ')
#     if len(mix) == 10:
#         print('Процесс прерван')
#         break


'break -> токтотуу же кесип таштоо'
'continue -> улантуу же аттап отуу'

# a = 0
# while a < 20:  #False
#     print('help')
#     # a = a + 6
#     a += 1

# i = 0
# while i < 5:
#     i += 1
#     if i == 3:
#         continue
#     print(i)


simvol = '!@#$%^&*()_+>/,|\\'

while True:
    password = input('Введите пароль: ')

    if len(password) < 8:
        print('Короткий')
    elif password.isalpha():
        print('Ошибка: только буквы')
    elif password.isdigit():
        print('Ошибка: только цифры')
    elif password.isalnum():
        print('Ошибка: буквы и цифры, но нет символов')
    elif '123' in password or 'abc' in password:
        print('Не повторять!')
    else:
        # Проверка спецсимволов
        has_symbol = False
        i = 0
        while i < len(password):
            if password[i] in simvol:
                has_symbol = True
                break
            i += 1

        if has_symbol:
            print('Надёжный пароль!')
            break
        else:
            print('Ошибка: нет спецсимволов!')




