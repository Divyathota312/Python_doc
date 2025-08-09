# python credit card validator program

# 1. remove any '-' or ' '
# 2. add all digits in the odd places from right to left
# 3. double every  second digit from right to left
#           (if result is a two-digit number ,
#            add the two-digit number together to get a single digit)
# 4. sum the totals of step 2 & 3
# 5. if sum is divisible by 10 the credit card # is valid


sum_odd=0
sum_even=0
total=0
# step-1
card_no=input("enter credit card number : ")
card_no=card_no.replace("-","")
card_no=card_no.replace(" ","")
card_no=card_no[::-1] # reverse string

# step-2
for x in card_no[::2]:
    sum_odd=sum_odd+int(x)  # int is used as we are operating on string and arthmetic operations cannot be performed
    
# step-3
for x in card_no[1::2]:
    x=int(x)*2
    if x>=10:
        sum_even+=(1+(x%10))
    else:
        sum_even+=x
        
# step-4
total=sum_even+sum_odd

# step-5
if total%10==0:
    print("VALID")
else:
    print("INVALID")        
    