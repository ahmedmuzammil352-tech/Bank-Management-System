import json
import random
import string
from pathlib import Path

class Bank:
     database='data.json'
     data=[]

     try:
          if Path(database).exists():
               with open(database) as fs:
                    data=json.loads(fs.read())
          else:
               print('no such file exist')
     except Exception as err:
          print(f'an exception occured as {err}')

     @staticmethod
     def update():
          with open(Bank.database,'w')as fs:
               fs.write(json.dumps(Bank.data))

     @classmethod
     def accountgenerate(cls):
          alphabet=random.choices(string.ascii_letters,k=3)
          num=random.choices(string.digits,k=3)
          spchar=random.choices('!@#$%^&',k=1)
          id = alphabet+num+spchar
          random.shuffle(id)
          return "".join(id)

     def createaccount(self):
          info = {
               'name':input('tell ur name:'),
               'age':int(input('tell ur age')),
               'email':input('tell ur email:'),
               'pin':int(input('tell ur 4 num pin:')),
               'accountno':Bank.accountgenerate(),
               'balance':0
          }
          if info['age']<18 or len(str(info['pin'])) !=4:
               print('sorry u cannot create ur account')
          else:
               print('account has been created successfully')
               for i in info:
                    print(f'{i}:{info[i]}')
               print('please note down ur account num')

               Bank.data.append(info)

               Bank.update()

     def deposit(self):
          accnum=input('plese tell ur account num:')
          pin=int(input('tell ur pin:'))

          userdata=[i for i in Bank.data if i['accountno']==accnum and i['pin'] ==pin]

          if userdata==False:
               print('sorry no data found')
          else:
               amount=int(input('how much u to deposit'))
               if amount>10000 or amount<0:
                    print('sorry the amount is too much u can deposit below 10000 ')
               else:
                    userdata[0]['balance']+=amount 
                    Bank.update()
                    print('amount deposited succesfully')

     def withdraw(self):
          accnum=input('plese tell ur account num:')
          pin=int(input('tell ur pin:'))

          userdata=[i for i in Bank.data if i['accountno']==accnum and i['pin'] ==pin]

          if userdata==False:
               print('sorry no data found')
          else:
               amount=int(input('how much u want to withdraw:'))
               if userdata[0]['balance']<amount:
                    print('sorry u dont have that much money ')
               else:
                    userdata[0]['balance']-=amount 
                    Bank.update()
                    print('amount withdrew succesfully')

     def details(self):
          accnum=input('plese tell ur account num:')
          pin=int(input('tell ur pin:'))

          userdata=[i for i in Bank.data if i['accountno']==accnum and i['pin'] ==pin]
          print('ur information are \n\n')
          for i in userdata[0]:
               print(f'{i}:{userdata[0][i]}')

     def updatedetails(self):
          accnum=input('plese tell ur account num:')
          pin=int(input('tell ur pin:'))
          
          userdata=[i for i in Bank.data if i['accountno']==accnum and i['pin'] ==pin]
          if userdata==False:
               print('no such user found')
          else:
               print('u cant change the age,accountno,balance')
               print('fill the details for change or leave it empty if no chnage')

               newdata={
                    'name':input('tell new name or press enter:'),
                    'email':input('tell ur new email or press enter'),
                    'pin':input('enter new pin or press enter:')
               }
               if newdata['name']=="":
                    newdata['name']=userdata[0]['name']
               if newdata['email']=="":
                    newdata['email']=userdata[0]['email']
               if newdata['pin']=="":
                    newdata['pin']=userdata[0]['pin']

               newdata['age']=userdata[0]['age']
               newdata['accountno']=userdata[0]['accountno']
               newdata['balance']=userdata[0]['balance']

               if type(newdata['pin'])==str:
                    newdata['pin']=int(newdata['pin'])

               for i in newdata:
                    if newdata[i]==userdata[0][i]:
                         continue
                    else:
                         userdata[0][i]=newdata[i]

               Bank.update()
               print('detials updated successfully')

     def delete(self):
          accnum=input('plese tell ur account num:')
          pin=int(input('tell ur pin:'))
          
          userdata=[i for i in Bank.data if i['accountno']==accnum and i['pin'] ==pin]
          if userdata==False:
               print('sorry no such data')
          else:
               check=input('press y if u actually delete the account or press n')
               if check=='n' or check=='N':
                    print('bypassed')
               else:
                    index=Bank.data.index(userdata[0])
                    Bank.data.pop(index)
                    print('account deleted successfully')
                    Bank.update()

user=Bank()
print('press 1 for creating an account')
print('press 2 for depositing the money in the bank')
print('press 3 for withdrawing money')
print('press 4 for details ')
print('press 5 for updating details')
print('press 6 for deleting ur account')

check=int(input('tell ur response:'))

if check==1:
     user.createaccount()

if check==2:
     user.deposit()

if check==3:
     user.withdraw()

if check ==4:
     user.details()

if check==5:
     user.updatedetails()

if check==6:
     user.delete()