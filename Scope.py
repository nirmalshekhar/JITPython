def calculate():
    total=100
    return total#local variable
print(calculate())
#print(total)-> name error


# total=50 #global scope or global variable
# def calcualte():
#     return total+100
# print(calcualte())
# print(total)

total=200 #Global Variable
def calculate():
    total=100 # local Variable
    return total
print(calculate())
print(total)

#when local and global are of same name
