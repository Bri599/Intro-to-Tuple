stuDetails=('Sam', 14)
print(stuDetails)
#tuple are immutable (cannot change)
address=("54","Candy town","Pizza state", "Fries", "123456")
print(address)
for b in address:
    print(b,end =' ')
house_number,Town_name,State_name,Country,Postal_Code=address
print(house_number)
print(State_name)
print(Postal_Code)

#a tuple can also be made without parntesis
My_tuple=23,89,43,97
print(My_tuple)

T=('llama',[16,7,100],(1,2,3))
print(T)
print(T[0])
print(T[1][1])
print(T[2][2])