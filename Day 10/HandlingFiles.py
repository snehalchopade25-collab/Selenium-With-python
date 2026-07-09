#example 1: writing data in text file
# file=open('C:/Testdata for Day10/Filehandlingday10demo.txt','w') #w-write,r-read,A-append
# file.write("Hello World\n")
# file.write("Hello World\n")
# file.write("Hello World\n")
# file.write("Hello World\n")
# file.write("Hello World\n")
# file.write("Hello World\n")
# file.write("Hello World")
# file.close()
# print('Done')

#example 2: read data from text file.
# file=open('C:/Testdata for Day10/Filehandlingday10demo.txt','r') #w-write,r-read,A-append
# # print(file.read())  #read all lines in file
# print(file.readline()) #read first line in file
# file.close()

#example 3: append(update) in exiting text file. if we use write method here it will oveeride data its not good .
file=open('C:/Testdata for Day10/Filehandlingday10demo.txt','a') #w-write,r-read,A-append
file.write('Hello python\n')
file.write('Hello python\n')
file.close()

