Y=('saurabh','ajay', 'sujeet','sanjay','sahil','shubham','Mayur')
print(type(tuple))
print(tuple)
x=list(Y)
x.insert(5,'Nikita')
print(x)
Y=tuple(x)
print(Y)
x.append("sasane")
Y=tuple(x)
print(Y)
s=("Ranjana",)
Y += s
print(Y)


x=list(Y)
x.pop(5)
Y=tuple(x)
# Unpack tuple
fruits = ("apple", "banana", "cherry")
(green,yellow,red)=fruits
print(green)

fruits = ("apple", "banana", "cherry",'apple','ber', 'Gauva','strawberry','orange','lime')
(  green, yellow , *red)=fruits
print(red)=['cherry', 'apple', 'ber', 'Gauva', 'strawberry', 'orange', 'lime']


(*green,yellow,red)=fruits
print(yellow)-orange
print(red)-lime
print(green)-['apple', 'banana', 'cherry', 'apple', 'ber', 'Gauva', 'strawberry']




























