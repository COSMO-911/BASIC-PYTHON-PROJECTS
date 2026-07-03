# Made with luhn alogrithm

'''
works with - (16 digit cards)
1)Visa
2)Mastercard
3)Discover
4)JCB (Japan Credit Bureau)
5)Diners Club International (Some US/Canada variations)
6)Rupay
'''

def main():
    isrunning = True
    while isrunning:
        Card_num = int(input("enter credit card number(16 digits) : "))
        numlst = [int(x) for x in str(Card_num)]

        if len(numlst) != 16:
            print("invalid Credit card number ")
            continue
        
        #doubling every other number
        for i in range(0,15,2):
            numlst[i]*=2
            if j > 9:
                numlst[j] -= 9   
        #sum every digit including  last isolated digit
        summ = sum(numlst)

        #Mod 10 test
        if summ%10 == 0:
            print("your credit card is Valid")
            isrunning = False
        else:
            print("invalid card")

main()
