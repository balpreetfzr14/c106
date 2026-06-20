name = input("enter your name:")
char = input("enter a character to find in your name:")
count = 0
i = 0
while i <len(name):
    if name[i] == char:
        count = count + 1
    i = i +1
print("the number of times",char,"appears in your name is",count)