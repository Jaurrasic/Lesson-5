print("Here we are going to discuss palindrome numbers")
user_input=int(input("enter a number"))
reversedNumber=0
temp=user_input

while user_input>0:
    digit=user_input%10
    reversedNumber=reversedNumber*10+digit
    user_input=user_input//10


    
if temp == reversedNumber:
    print("Number is palindrome!!")
else:
    print("The number is not palindrome!!")