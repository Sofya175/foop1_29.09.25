# else и while
# else выполняется, если цикл завершился естественно

# count = 0
#
# while count < 3:
#     if count == 1:
#         count += 1
#         continue
#     print(count)
#     count += 1
# else:
#     print('Цикл завершен') # если цикл завершился естественно

#-------------------
# num = 6 # 0...10
# attempts = 0
#
# while attempts < 3:
#     quess = int(input('Введите число: '))
#     attempts += 1
#     if quess == num:
#         print('Ура, угадали')
#         break
#     elif quess > num:
#         print('Ваше число больше загаданного')
#     else:
#         print('Ваше число меньше загаданного')
# else:
#     print('Попытки закончились') # если цикл завершиося естественно
# -------------------

# import random # Модуль (import) random
#
# num = random.randint(0,10) # 0...10
# attempts = 0
#
# while attempts < 3:
#     quess = int(input('Введите число: '))
#     attempts += 1
#     if quess == num:
#         print('Ура, угадали')
#         break
#     elif quess > num:
#         print('Ваше число больше загаданного')
#     else:
#         print('Ваше число меньше загаданного')
# else:
#     print('Попытки закончились. А выше число:') # если цикл завершиося естественно
# -------------------

import random
for i in range(10, -1, -1):
    print(i)


# ------------------- Или

import random
for i in reversed(range(11)):
    print(i)
for i in reversed(range(5, 26, 5)):
    print(i)