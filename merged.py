with open('codingal.txt') as fp:
    date1 = fp.read()

with open('repeated.txt') as fp:
    date2 = fp.read()

date1 += "\n"

date1 += date2
print("merging two files")
with open ("mergedfile.txt", 'w') as fp:
    fp.write(date1)