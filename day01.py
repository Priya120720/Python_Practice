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

def count_vowels_consonants(s):
    vowel = "aeiou"
    vcount = 0
    ccount = 0
    for char in s.lower():
        if char.isalpha():
            if char in vowel:
                vcount+=1
            else:
                ccount+=1
    return vcount,ccount

assert count_vowels_consonants("Hello, World 123") == (3, 7)
assert count_vowels_consonants("") == (0, 0)
assert count_vowels_consonants("AEIOU") == (5, 0)
assert count_vowels_consonants("123 !!!") == (0, 0)
print("All tests passed!")