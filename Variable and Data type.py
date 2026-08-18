print('                             :Student Record:')

Name =  input('Enter student Name:')
age = (int(input('Enter student age:')))

cg = (float(input('Enter student CGPA:')))
fee = (bool(input('Enter fee status:')))

print('Student Name:',Name)
print('Student Age:',age)
print('Student CGPA:',cg)
print('Fee Paid:',fee)
print(type(Name))
print(type(age))
print(type(cg))
print(type(fee))




print('                            :Product Record:')

pro = input('Enter product name:')
pric = (float(input('Enter product price:')))

Quan = (int(input('Enter product quantity:')))
bil = (pric * Quan)

print('Product Name:',pro)
print('Product Price:',pric)
print('Product Quantity:',Quan)
print('Total Bill:',bil)
