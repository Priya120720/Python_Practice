# def is_palindrome(s):
#     s = s.lower()
#     s = "".join(s.split())
#     t = s[::-1]
#     if s==t:
#         return True
#     else:
#         return False
# result = is_palindrome("")
# print(result)

def is_palindrome(s):
    s = "".join(s.lower().split())
    t = s[::-1]
    result = ""
    for i in s:
        if i.isalnum():
            result = i
    return t == result
result = is_palindrome("A man, a plan, a canal: Panama")
print(result)

# def count_vowels_consonants(s):
#     vowel = "AEIOUaeiou"
#     vcount = 0
#     ccount = 0
#     result = ""
#     for char in s:
#         if char.isalpha():
#             result += char
#     for i in range(len(result)):
#         if result[i] in vowel:
#             vcount += 1
#         else:
#             ccount += 1
#     return ccount,vcount

# result = count_vowels_consonants("Hello, World 123")
# print(result)