s="madan"
j=len(s)-1
for i in range(len(s)):
    if s[i]==s[j]:
        j-=1
    else:
        print("Not a palindrome")
        break
else:
    print("Palindrome")
