import time
password =1234
balance = 7000
print('welcome to the penta bank ')
print('insert your card')
print('press 1.yes 0.no')
card=int(input())
if card==1:
    print('select the language ')
    print('1. english 2.kannada 3. telgu')
    lang=int(input())
    if lang==1:
        print('enter your pin')
        pin=int(input())
        if pin==password:
            print('select the options ')
            print('press 1.balance 2.withdraw')
            choice=int(input())
            if choice==1:
                print('your available balance is ',balance)
            elif choice==2:
                print('enter the amount')
                amt=int(input())
                if (amt % 100 == 0):
                    if(amt<=balance):
                        print('your transaction is processing')
                        time.sleep(4)
                        print('please collect your cash')
                        time.sleep(4)
                        print('do u want to check your balance')
                        print('press 1.yes 2.no')
                    else:
                        print('insufficient balance')
                else:
                    print('please enter in multiples of 100')
                choice1=int(input())
                if choice1==1:
                    print('your available balance is ',balance-amt)
                else:
                    print('thank you visit again')
            else:
                print('invalid option ')
        else:
            print('wrong pin')
    else:
        print('please select only english')
else:
    print('insert the card properly ')