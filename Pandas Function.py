import pandas as pd

a = { 
        'Name' :  ['Ayesha','Sharni','Mohtarma','Churail','Motii'],
        'Age' : [19,20,18,19,21],
        'Marks' : [75,78,81,85,90]
}

b = pd.DataFrame(a)
print(b)

print(b['Name'])
print(b['Marks'])

print(b.iloc[0])
print(b.iloc[4])

print(b['Marks'].sum())
print(b['Marks'].max())
print(b['Marks'].min())

print(b[b['Marks'] >= 80])

b['Result'] = ['Fail','Pass','Pass','Pass','Pass']
print(b)