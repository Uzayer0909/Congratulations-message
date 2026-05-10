print("Enter Marks Obtained ijn 4 subjects: ")

math = int(input("maths :"))
english = int(input("english"))
science = int(input("science :"))
agriculture = int(input("agriculture"))




sum = math+english+science+agriculture
print("sum of math,english,science,agriculture", sum)

perc = (sum/400)*100


print(end="percentage Mark = ")
print(perc)