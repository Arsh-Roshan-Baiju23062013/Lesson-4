print("Welcome to sum and percent calculator of overall subject marks!")

math=float(input("Entet your marks in Maths :"))
Science=float(input("Entet your marks in Science :"))
English=float(input("Entet your marks in English :"))
Arabic=float(input("Entet your marks in Arabic :"))

sum=math+Science+English+Arabic

print("sum of all your marks is :", sum)

perc=(sum/400)*100

print(end ="Pecentage Mark=")
print(perc)