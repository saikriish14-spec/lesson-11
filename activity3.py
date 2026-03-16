num = int(input("Enter Your Number"))
sum=0
temp = num
while temp > 0:

    digit= temp % 10
    temp=temp//10


    sum=sum + digit**3
    print(digit) 


if num == sum:
    print("It's an Armstrong Numnber")
else:
    print("Its Not")