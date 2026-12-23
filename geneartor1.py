# genrator --> its like a itreator but its a fuction that can be used in for loop 
# its basicaly like a pause a fuction , return a value , then resume the function 
# use yield insted of "return" 
# you can itreate without storing everthing in the memory 
# return = pouring bucket 
# yield = pouring bucket with a hole in it (drips out one at a time)

def count_to(n):
    count = 1 
    number = []
    while count <=n:
        number.append(count)
        count +=1 
    return number  #problem with this return fuction is when we use the n very large we get memory error 

number = int(input("enter the number to be counted to: "))
for n in count_to(number):
    print(n)


# converting to genrator 

def count_to_gen(n):
    count = 1 
    while count <= n:
        yield count
        count +=1 

numbers = int(input("enter the number to be counted to: "))
for n in count_to_gen(numbers):
    print(n)





#  as the thing are been processed one by one through "yield"  insted of all at once this makes the thing easy  