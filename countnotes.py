x = input("How much do you want to withdraw?") 
x = int(x)
y = x // 100
print("number of 100 rupee notes given",y)
z = x - (y * 100)
print("number of 50 rupees given",z//50)
a = z - z//50 * 50
print("numbers of tens need",a // 10)