print('       WELCOME TO ATM')
db={'cust1':['ROY',1234,45000],'cust2':['JOY',1234,95000]} #example database
c=1
while c==1:
    print('     SELECT YOUR OPTION')
    print('     ------------------')
    print('1) CHECK BALANCE')
    print('2) DEPOSIT')
    print('3) WITHDRAW')
    print('4) EXIT')
    ch=int(input('Enter your choice (1,2,3 or 4):'))
    print('----------------------------')

    #choice 1
    if ch==1:
        identity=input('Please enter your customer id(reference cust1 or cust2):')
        if identity in db:
            attempt=1
            while attempt<4:
                pword=int(input('Enter Pin(eg 1234):'))
                if db[identity][1]==pword:
                    print('Available Balance:',db[identity][2])
                    break
                else:
                    print('WRONG PIN')
                    print('Attempt No.',attempt)
                attempt=attempt+1
            else:
                print('Unsuccessful trials surpassed try again after 24 hrs')
                break
            
        else:
            print('ID not found')
        print('--------------------')
        n=input('Do you want to continue enter 1 else press other key').lower()
        if n=='1':
            continue
        else:
            c=2

    #choice 2
    elif ch==2:
        identity=input('Please enter customer id in which you want to deposit(reference cust1 or cust2):')
        if identity in db:
            amount=int(input('Enter amount to deposit:'))
            db[identity][2]+=amount
            print('Deposited successfully')
        else:
            print('ID not found')
            continue
        n=input('Do you want to continue enter 1 else press other key').lower()
        if n=='1':
            continue
        else:
            c=2
            
    #choice 3
    elif ch==3:
        identity=input('Please enter customer id to withdraw(reference cust1 or cust2):')
        if identity in db:
            amount=int(input('Enter amount to withdraw:'))
            if db[identity][2]>amount:
                attempt=1
                while attempt<4:
                    pword=int(input('Enter Pin(eg 1234):'))
                    if db[identity][1]==pword:
                        db[identity][2]-=amount
                        print('Withdrawn Successfully')
                        break
                    else:
                        print('WRONG PIN')
                        print('Attempt No.',attempt)
                    attempt=attempt+1
                else:
                    print('Unsuccessful trials surpassed try again after 24 hrs')
                    break
            else:
                print('Insufficient Balance')
        else:
            print('ID not found')
            continue
        n=input('Do you want to continue enter 1 else press other key').lower()
        if n=='1':
            continue
        else:
            c=2
            
    #choice 4
    elif ch==4:
        c+=1

    #wrong choice
    else:
        print('Invalid choice')
else:
    print('    THANKS FOR USING ATM')
