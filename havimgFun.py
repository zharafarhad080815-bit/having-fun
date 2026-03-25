text=str(input("enter a string: "))
print("the string is: ",text)
print("the length of the string is: ",len(text))
print("the string in uppercase is: ",text.upper())
print("the string in lowercase is: ",text.lower())
reversed_text=text[::-1]
print("the reversed string is: ",reversed_text)
text+=" World"
print("the updated string is: ",text)
print("the string starts with 'Hello': ",text.startswith("Hello"))
print("the string ends with 'World': ",text.endswith("World"))
print("the string contains 'lo Wo': ", "lo Wo" in text)
