def is_palindrome(s):
    s = s.lower()
    s = "".join(s.split())
    t = s[::-1]
    if s==t:
        return True
    else:
        return False
result = is_palindrome("")
print(result)