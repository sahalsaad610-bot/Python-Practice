num= [30,34,45]
num2=[54,23]

num.append(40)
print(num)

num.extend(num2)
print(num)

num.insert(3,'Ayesha')
print(num)

num.remove(34)
print(num)

x=num.pop(0)
print(num)
print(x)


print(num.clear())