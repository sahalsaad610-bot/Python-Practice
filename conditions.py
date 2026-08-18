num = int(input('Enter Marks:'))
per = int(input('Enter Attendence %:'))

if( num >= 50):
     if( per >= 75):
          print('Pass')
     else:
          print('Low Attendence')   
else:
        print('Fail')          