import random
computer = random.randint(1,6)
you = input("Podaj liczbe: ")
even=  you == computer
print(f'You Won {even}')