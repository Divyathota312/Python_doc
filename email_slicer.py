email=input("enter your email:")
# index is build in function which returns number as output
index=email.index("@")
username=email[:index]
domain=email[index:]

print(f"your username is {username}and domain is {domain}")
