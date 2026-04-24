class bank:
    client = []
    def __init__(self,owner):
        self.owner=owner
        self.balance=0
    def deposit(self,amount):
        if amount > 0:
            self.balance+=amount
            print("ваш счте пополнен на",amount)
        else:
            return "операция невозможна"
    def withdraw(self,amount):
        if amount > 0:
            if amount<= self.balance:
             self.balance-=amount
             print("с вашего счета снято",amount)
            else:
             print("недостаточно средств")
        else:

            print("операция невозможна")


    def info(self):
       print ("владелец:",self.owner)
       print ("текущий баданс:",self.balance)

client =[]
while  True:
 print("Меню:")
 print("1)создать счет")
 print("2)пополнить счет:")
 print("3)снять деньги:")
 print("4)показать информацию")
 print("5)0 — выход")
 choise=int(input("выберите:"))
 if choise==1:
     name=input("введите имя")
     client.append(bank(name))
     print("счет создан")
 elif choise==2:
     names=input("введите имя пользователя")
     found=False
     for i in client:
      if i.owner==names:
         found=True
         amount=int(input("введите сумму на которую вы хотиту пополнить баланс:"))
         i.deposit(amount)
     if not found:
       print("слиент не найден")

 elif choise==3:
     names = input("введите имя пользователя")
     found = False
     for i in client:
         if i.owner == names:
             found = True
             amount2 = int(input("введите сумму которую вы хотите снять:"))
             i.withdraw(amount2)
         else:
             print("слиент не найден")
 elif choise==4:
     if client:
      for i in client:
       i.info()

     else:
         print("сначлаа создайте счет")
 elif choise==5:
     print("exciting")
     break
 else:
    print("невернвй выбор")