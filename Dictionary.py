std = {
            'Name' : 'Talha',
            'Age' : 45,
            "city" : "Lahore"
}

print(std['Name'])

std['course'] = "Python"
print(std)

std['Age'] = 40
print(std)

std.pop('city')
print(std)