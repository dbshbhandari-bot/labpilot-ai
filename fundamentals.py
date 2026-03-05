username = input("Enter user name: ")

if len(username)<=0:
    (input("Please enter a username:"))
elif len(username)>=12:
    print('it is more then 12 characters sorry ,can you type less then that')
    pass
elif not username.find(' ')==-1:
    print('it has space , we cannot take that ')
    pass
elif not username.isalpha():
    print('it contain digit sorry , i need character without the digit')
else:
    print(f'(you have done everything right,thank you {username}')
