# Циклы (DRY - Don't repeat Yourself)
# for count in range(s, s, s)
# s - start (не включая)
# s - stop (не включая последнее число) аor i in range(10): = for i in range(0, 10, 1):
# s - step (1 - по умолчанию)
import turtle

count = 0  # число фигур
sides = 0
N = 8
M = 4
turtle.speed(0)  # мнгновенная скорость
# переносим "черепаху" на 50 вверх и на 30 влево

# turtle.penup()
# turtle.goto(-30, 50)
# turtle.pendown()

# for i in range(sides): # или for _ in range(sides):
while count < N:  # 8
    while sides < M: # 4
        turtle.forward(100)
        turtle.right(360 / M)
        sides += 1
    turtle.right(360 / N)
    count += 1
    sides += 0

turtle.mainloop()
