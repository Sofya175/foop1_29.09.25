# Циклы (DRY - Don't repeat Yourself)
# for count in range(s, s, s)
# s - start (не включая)
# s - stop (не включая последнее число) аor i in range(10): = for i in range(0, 10, 1):
# s - step (1 - по умолчанию)
import turtle

# count = 0
sides = 8

for i in range(sides): # или for _ in range(sides):
# while count < sides:
    turtle.forward(100)
    turtle.right(360 / sides)
    # count += 1  # инкремент счётчика

turtle.mainloop()