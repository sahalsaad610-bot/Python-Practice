import pandas as pd
a = {
        "Name": ['Ahsan','Ali','Sahal'],
        "Age": [20,21,19],
        "Marks" : [75,78,90]
        }
b = pd.DataFrame(a)   
print(b)   
print(b[['Name','Marks']])
print(b.iloc[0])

print(b['Marks'].sum())
print(b[b['Marks'] >= 76])

b['Result'] = ["pass", "pass"," fail"]
print(b)