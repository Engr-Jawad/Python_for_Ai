


strr = str(input("enter string : "))

# finding  the longest word in the string .
""" words = strr.split()
longest = ""
for word in words :
    if len(word) > len(longest):
        longest = word
print("longest word in the string : ",longest)"""



# revese the string 
""" rev = ""
for char in strr:
    rev = char + rev
print("reverse string : ",rev)
"""

# palindrome 
"""
rev =""
for char in strr:
    rev = char + rev
if rev == strr:
    print("string is palindrome")
else:
    print("string is not palindrome ")
    """


# checking the whole sentece that it is palindrome or not 
rev = ""
strr = strr.lower().replace(" ", "")

for char in strr:
    rev = char + rev

if rev == strr:
    print("The whole sentence is palindrome.")
else:
    print("The whole sentence is not palindrome.")

