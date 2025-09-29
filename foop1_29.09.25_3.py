# Циклы (DRY - Don't repeat Yourself)
# for count in range(s, s, s)
# s - start (не включая)
# s - stop (не включая последнее число) аor i in range(10): = for i in range(0, 10, 1):
# s - step (1 - по умолчанию)

N = 10

for i in range(1, N + 1):
    if i % 2 == 0:
        print('Второй')
    else:
        print('Первый')