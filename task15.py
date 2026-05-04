def login(username,password):
    if username=="admin"and password=="1234":
       return "login successful"
    else:
     return "invalid login"
print(login("admin","1234"))
