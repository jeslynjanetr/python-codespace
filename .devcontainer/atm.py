b=500
pin=1234
chances=3
print('********WELCOME TO SBI**********')
while chances>=0:
    x=int(input('enter pin number:'))
    if x ==pin:
        print('*******login successful*********')
        x=int(input('press 1 to continue:'))
        if x == 1: 
            print('1.check balance')
            print('2.withdraw amount')
            print('3.exit')
            d=int(input('enteryour choice:'))
            if d==1:
                print('yourbalance is:')
                print(b) 
            elif d == 2:
                w = int(input('enter amount to withdraw:'))
                if w<b:
                    print('withdraw successful')
                    b=b-w
                else:
                    print('insufficient funds')
            else:
                print('*******invalid password*****')
                chances=chances-1
                if chances==0:
                   print('*********amount blocked************')
                   break



