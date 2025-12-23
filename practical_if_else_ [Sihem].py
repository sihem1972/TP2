FirstName=input("enter your FirstName: ") 
LastName=input("enter your LastName: ")
if  (FirstName!= "" and LastName!=""):
    print("Welcome, ",FirstName,LastName,"!")
else:
    print("Error: both First name and Last name must be provieded")
username=input("enter your username: ") 
password=input("enter your passWord: ")
if  (username =="admin" and password=="123"):
    print("Login successful")
elif(username !="admin" and password=="123"):
    print("Error: invalid username")
else:
    print("Error: invalid password")