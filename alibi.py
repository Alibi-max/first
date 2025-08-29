#number1 = int(input())
#number2 = int(input())
#if number1 == number2:
#    print("Они равны")
#elif  number1 > number2:
#    print("Первое число больше")
#else:
#    print("Второе число больше")

years = int(input())
if years%400==0:
    print("Высокосный")
elif years%100==0:
    print("НЕ высокосный")
elif years%4==0:
    print("Высокосный")
else:
    print("НЕ высокосный")