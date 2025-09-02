Nume=int(input("Enter the amount you need to withdraw :"))
num1=Nume//100
num2=(Nume%100)//50
num3=((Nume%100)%50)//10

print("Number of Notes of 100 rupees are :", num1)
print("Number of Notes of 50 rupees are :", num2)
print("Number of Notes of 10 rupees are :", num3)