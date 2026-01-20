with open('text1.txt','w') as file:
    file.write("Hi!I am Kavya panchal and i am 13 yrs old")
file.close()

with open('text1.txt', 'r') as file:
    date = file.readlines()
    for line in date:
        word = line.split()
        print(word)
file.close()