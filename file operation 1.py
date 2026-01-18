file= open('test.txt', 'r')

print(file.read())

file.close()

file = open('test.txt', 'r')

print("\n read in parts \n")

print(file.read(10))

file.close()

file = open('test.txt', 'a')

file.write("\n Hi, My name is Kavya.")

file.close()