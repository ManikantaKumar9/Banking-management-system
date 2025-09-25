import mysql.connector
def connection():
        conn = mysql.connector.connect(
                        host="localhost",
                        user="root",
                        password="password-here",
                        database="bank",port='3308'
                        )
        cursor = conn.cursor()
        return conn,cursor

def entry():
    print("-"*105)
    print("1.user login")
    print("2.admin login")
    dec=input("enter option:")
    ##user##
    if dec=='1':
        #usermenu
        def user_menu():
                while True:
                    print("-"*105)
                    
                    print('1.view account details')
                    print('2.debit amount')
                    print('3.credit amount')
                    print('4.pin change')
                    print('5.statement')
                    print('6.exit')
                    dec=input('enter option:')
                    class CreditDebit:
                        def __init__(self,n,acc_no,):
                            self.n=n
                            self.acc_no=acc_no
                        def credit(self):
                            #con
                            conn,cursor=connection()
                            #con
                            cursor.execute("update users set balance=balance+%s where account_no=%s",(self.n,self.acc_no))
                            conn.commit()
                            cursor.execute("select balance from users where account_no=%s",(acc_no,))
                            bal=cursor.fetchone()
                            cursor.execute("insert into transactions(account_no,action,amount,closing_balance) values(%s,%s,%s,%s)",(self.acc_no,'credit',self.n,bal[0]))
                            conn.commit()
                            cursor.close()
                            conn.close()
                            return "amount added successfully :)"
                        def debit(self):
                            #con
                            conn,cursor=connection()
                            #con
                            cursor.execute("select balance from users where account_no=%s",(self.acc_no,))
                            balance=cursor.fetchone()
                            if self.n<=balance[0]:
                                cursor.execute("update users set balance=balance-%s where account_no=%s",(self.n,self.acc_no))
                                conn.commit()
                                cursor.execute("select balance from users where account_no=%s",(self.acc_no,))
                                bal=cursor.fetchone()
                                cursor.execute("insert into transactions(account_no,action,amount,closing_balance) values(%s,%s,%s,%s)",(self.acc_no,'debit',self.n,bal[0]))
                                conn.commit()
                                return "amount withdraw successfully :)"
                            else:
                                return "insufficient balance!!!try again"
                            
                    #account details section  
                        
                    if dec=='1':
                        print(105*"-")
                        #con
                        conn,cursor=connection()
                        #con
                        cursor.execute('select * from users where account_no=%s',(acc_no,))
                        account_details=cursor.fetchone()
                        lis=['account number:','full name:','account type:','pin:','bank balance:']
                        for i in range(len(lis)):
                            print(lis[i],account_details[i])
                        conn.close()
                        cursor.close()
                        
                    #debit section
                    elif dec=='2':
                        print(105*"-")
                        amt=int(input("enter money how much do you taking:"))
                        if amt%100==0:
                                obj=creditDebit(amt,acc_no)
                                res=obj.debit()
                                print('-'*105)
                                print(res)

                        else:
                                print("-"*105)
                                print("please enter an amount multiple of 100's")
                                
                    #credit section
                    elif dec=='3':
                        print("-"*105)
                        amt=int(input("enter money how much do you adding:"))
                        if amt>=500:
                                obj=creditDebit(amt,acc_no)
                                res=obj.credit()
                                print('-'*105)
                                print(res)
                        
                        else:
                                print("-"*105)
                                print("minimu deposit amount is 500 !!!")
                        
                                
                    #pin change
                    elif dec=='4':
                        #con
                        conn,cursor=connection()
                        #con
                        print('-'*105)
                        entered_old_pin=input("please enter your old pin:")
                        cursor.execute("select pin from users where account_no=%s",(acc_no,))
                        old_pin=cursor.fetchone()
                        if entered_old_pin==old_pin[0]:
                            new_pin=input('enter your new pin:')
                            cursor.execute("UPDATE users SET pin = %s WHERE account_no = %s", (new_pin, acc_no))
                            conn.commit()
                            conn.close()
                            cursor.close()
                            print('-'*105)

                            print("pin changed successfully")
                        else:
                            print("-"*105)
                            print("you entered a wrong old pin!!!try again")
                        
                    #statement section
                    elif dec=='5':
                        print("-"*105)
                        print("enter duration period:)")
                        print(105*"-")
                        start_date=input("start date in format(year-month-date):")
                        end_date=input("end date in format(year-month-date):")
                        print('-'*105)
                        #con
                        conn,cursor=connection()
                        #con
                        cursor.execute("select * from transactions where account_no=%s and txn_date between %s and %s",(acc_no,start_date,end_date))
                        txns=cursor.fetchall()
                        print ("transaction ID".ljust(21),"type".ljust(21),"amount".ljust(21),"date".ljust(21),"closing balnace".ljust(21))
                        print("-"*105)
                        for txn in txns:
                            for val in range(len(txn)):
                                if val!=1:
                                    print(str(txn[val]).ljust(22),end="")
                            print()
                        cursor.close()
                        conn.close()

                        
                    #exit 
                    elif dec=='6':
                        entry()
                        
                    #invalid option
                    else:
                        print(105*"-")
                        print('invalid option!! select a valid option')
                
        def logsign():#function for login or signup
            while True:
                    print("-"*105)
                    print('1.login')
                    print('2.signup')
                    dec=input('enter option:')
                    global acc_no
                    global pin
                    if dec=='1':
                        #con
                        conn,cursor=connection()
                        #con
                        acc_no=input('enter your account number:')
                        pin=input('enter your pin:')
                        cursor.execute("SELECT * FROM users WHERE account_no = %s AND pin = %s", (acc_no, pin))

                        user = cursor.fetchone()

                        if user:
                            print("-"*105)
                            print("✅ Login successful! Welcome,", user[1])
                            cursor.close()
                            conn.close()
                            user_menu()
                        
                        else:
                            print('-'*105)
                            print("❌ Invalid account number or PIN")
                            cursor.close()
                            conn.close()
                            while True:
                                    print(105*"-")
                                    print('1.exit')
                                    print('2.try again')
                                    dec=input('enter option:')
                                    if dec=='1':
                                        entry()
                                    elif dec=='2':
                                        logsign()
                                    else:
                                        print(105*'-')
                                        print("invalid option !!try again")
                            print('-'*105)
                    elif dec=='2':
                        #con
                        conn,cursor=connection()
                        #con
                        name=input('enter your name:')
                        acc_type=input('account type(savings/current):')
                        pin=input('set your pin:')
                        cursor.execute('insert into users(name,account_type,pin) values(%s,%s,%s)',(name,acc_type,pin))
                        conn.commit()
                        new_account_no = cursor.lastrowid
                        print("✅ account created successfully!")
                        print("-"*105)
                        print(f"your account number is: {new_account_no}")
                        print("please login with created account")
                        cursor.close()
                        conn.close()
                    else:
                        print('-'*105)
                        print('invalid option!!!try again')
                
        logsign()    
    ##admin##
    elif dec=='2':
                 admin_id=input("enter your ID:")
                 #con
                 conn,cursor=connection()
                 #con
                 cursor.execute("select * from admin where admin_id=%s",(admin_id,))
                 admin_details=cursor.fetchone()
                 if admin_details:
                         password=input("enter your password:")
                         if password==admin_details[1]:
                                 print("login successfully")
                                 conn.close()
                                 cursor.close()
                                 while True:
                                         print("1.view all users")
                                         print("2.view complete user details")
                                         print("3.view complete transactions of user")
                                         print("4.view complete trasactions of particular day")
                                         print("5.exit")
                                         dec=input("choose one option:")
                                         if dec=='1':
                                                 conn,cursor=connection()
                                                 cursor.execute("select * from users")
                                                 users_details=cursor.fetchall()
                                                 conn.close()
                                                 cursor.close()
                                                 print ("account_number".ljust(21),"user_name".ljust(21),"account_type".ljust(21),"pin".ljust(21),"total_balance".ljust(21))
                                                 print("-"*105)
                                                 for rec in users_details:
                                                    for val in rec:
                                                            print(str(val).ljust(22),end="")
                                                    print()

                                         elif dec=='2':
                                                 user_acc=int(input("enter user account number:"))
                                                 conn,cursor=connection()
                                                 cursor.execute("select * from users where account_no=%s",(user_acc,))
                                                 users_details=cursor.fetchone()
                                                 conn.close()
                                                 cursor.close()
                                                 print ("account_number".ljust(21),"user_name".ljust(21),"account_type".ljust(21),"pin".ljust(21),"total_balance".ljust(21))
                                                 print("-"*105)
                                                 for rec in users_details:
                                                        print(str(rec).ljust(22),end="")
                                                 print()
                                                    

                                         elif dec=='3':
                                                 user_acc=int(input("enter user account number:"))
                                                 conn,cursor=connection()
                                                 cursor.execute("select * from transactions where account_no=%s",(user_acc,))
                                                 user_txns=cursor.fetchall()
                                                 conn.close()
                                                 cursor.close()
                                                 print ("txn_id".ljust(21),"action".ljust(21),"amount".ljust(21),"txn_date".ljust(21),"closing_balance".ljust(21))
                                                 print("-"*105)
                                                 for rec in user_txns:
                                                         for val in range(len(rec)):
                                                                 if val!=1:
                                                                    print(str(rec[val]).ljust(22),end="")
                                                         print()

                                         elif dec=='4':
                                                 input_date=input("enter on which date transaction you need in yyyy-mm-dd format:")
                                                 conn,cursor=connection()
                                                 cursor.execute("select * from transactions where date(txn_date)=%s",(input_date,))
                                                 txns=cursor.fetchall()
                                                 conn.close()
                                                 cursor.close()
                                                 print ("txn_id".ljust(21),"acc_number".ljust(21),"action".ljust(21),"amount".ljust(21),"closing_balance".ljust(21))
                                                 print("-"*105)
                                                 for rec in txns:
                                                         for val in range(len(rec)):
                                                                 if val!=4:
                                                                    print(str(rec[val]).ljust(22),end="")
                                                         print()
                                         elif dec=='5':
                                                 entry()

                                         else:
                                                 print("invalid option!!!please select a valid option")
                        
                 else:
                      print("ID not found!!!!")
    ##invalid option neither admin nor user
    else:
        print("-"*105)
        print('invalid option!!select a valid option!!')
        entry()
entry()
