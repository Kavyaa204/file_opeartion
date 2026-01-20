new_file = open('new_file.txt', 'x')
new_file.close()

import os
print("checking if my_File exists or not...")
if os.path.exists("my_file.txt"):
    os.remove("my_file.txt")
else:
    print("the file does not exist")

my_file = open('my_file.txt', 'w')
my_file.write("Hi!!, am Kavya and am 13 years old")
my_file.close()

os.remove("kavya.txt")

os.rmdir('jainil')