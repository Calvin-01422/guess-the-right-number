import random

b = random.randint(1,100)
while True:
  a = int(input("Enter the number  between 1 and 100: "))
  if(a==b):
        print("you have guessed the right number ")
        break
  elif(a>b):
        print("too high")
        
  elif(a<b):
        print("too low")
        



   