import pandas as pd

a = { 
        'Name' :  ['Ayesha','Sharni','Mohtarma','Churail','Motii'],
        'Age' : [19,20,18,19,21],
        'Marks' : [75,78,81,85,90]
}

b = pd.DataFrame(a)
print(b)
print(b.head(1))
print(b.tail(1))
print(b.shape)
print(b.columns)
print(b.size)
print(b.Age)
print(b.dtypes)
print(b.values)
print(b.index)
