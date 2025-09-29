# Циклы (DRY - Don't repeat Yourself)
# for count in range(s, s, s)
# s - start (не включая)
# s - stop (не включая последнее число) аor i in range(10): = for i in range(0, 10, 1):
# s - step (1 - по умолчанию)

#string = input('Введите любую строку ')

#while string != ' ':
#    string = input('Введите любую строку ')

#string = input('Вы ничего не ввели. Программа завершена')

# loop = True
#
# while loop:
#     string = input('Введите любую строку ')
#     if not string:
#         #break # разрешает прервать цикл в любом месте (действует только на данный цикл)
#         loop = False
#
# string = input('Вы ничего не ввели. Программа завершена')
#
# for i in range(30):
#     if i > 5:
#         break
#     print(i)

# for i in range(30):
#      if i == 5:
#          continue # пропустить текущую итеррацию и перейти к слующей
#      print(i)

# for i in range(101):
#     if i % 10 ==3 # Остаток от деления на 10 всегда показывает на что заканчивается число
#         print(i)

# for i in range(101):
#     if i % 10 == 3  # Остаток от деления на 10 всегда показывает на что заканчивается число
#         continue
#     print(i)
#
#----------------------
# string = input('Введите любую строку или exit для завершения ')
#
# while string != 'exit':
#     print('Вы ввели: ' + string)
#     string = input('Введите любую строку или exit для завершения ')
#     #continue
# print('Вы ввели: exit. Программа завершена.')
#----------------------
# Loop = True
# while True:
#     string = input('Введите любую строку или exit для завершения ')
#     if string == 'exit':
#         loop = False # 0
#     print('Вы ввели: ' + string)
#
# print('Вы ввели: exit. Программа завершена.')
#----------------------
# Моржовый оператор (walrus operator - :=) с версии 3.8 - Присваивает значение перемененой, передает значение вовне.
# while (string := input('Введите любую строку или exit для завершения: ')) != 'exit':
#     print('Вы ввели: ' + string)
#
# print('Вы ввели: exit. Программа завершена.')

N = 10
while (num := int(input('Введите любое целое число не более 10: '))) <= N:
    print('Вы ввели число: ' + str(num)) # или через ","

print('Вы ввели чиcло более 10. Программа завершена.')


