age=int(input("Please tell me your age: "))
print("You are currently",age,"years old.",end="\n")
for i in range(10,40,10):
	print("In",i,"years, you'll be",age+i,"years old.",end="\n")