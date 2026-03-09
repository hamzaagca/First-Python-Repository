import random
Lottery=random.randint(0,99)
guess= int(input("Enter a number:"))
Lottery_digit1= Lottery // 10
Lottery_digit2= Lottery % 10
guess_digit1= guess // 10
guess_digit2= guess % 10
print("Lottery number is",Lottery)
if guess==Lottery:
    print("Perfect match $10.000")
elif guess_digit1==Lottery_digit2 and guess_digit2==Lottery_digit1:
    print("correct numbers wrong order $3.000")
elif (guess_digit2==Lottery_digit1) or (guess_digit2==Lottery_digit2) or (guess_digit1==Lottery_digit1) or (guess_digit1==Lottery_digit2):
    print("Only one number matches $1.000")
else:
    print("No matches try again later")