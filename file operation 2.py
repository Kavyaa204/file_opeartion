file_read = open("test.txt",'r')
print("file in read mode")
print(file_read.read())
file_read.close()

file_write = open("test.txt",'w')

file_write.write("file in write mode")
file_write.write("hi, I am Kavya Panchal")
file_write.close()

file_append = open("test.txt",'a')
file_append.write("file append mode")
file_append.write("hi, I am Kavya Panchal")
file_append.close()