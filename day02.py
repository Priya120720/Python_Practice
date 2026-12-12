def celsius_to_fahrenheit(c):
    return c* (9/5)+32 
result = celsius_to_fahrenheit(100)
print(result)

def is_even(n):
    return n%2 == 0 
result = is_even(7)
print(result)

# def max_of_three(a, b, c):
#     if a>b and a>c:
#         return a
#     elif b>c and b>a:
#         return b
#     else:
#         return c
# result = max_of_three(4, 9, 2)
# print(result)

# def calculate_bill(amount, tip_percent=10, people=1):
#     total = 0
#     total = amount+(tip_percent*10)/people
#     return total
# result = calculate_bill(1000)
# print(result)

# def grade(marks):
#     if marks >=90:
#         return "A"
#     elif marks>=80 or marks<=89:
#         return "B"
#     elif marks>=70 or marks<=79:
#         return "C"
#     elif marks>=60 or marks<=69:
#         return "D"
#     elif marks <60:
#         return "F"
#     else:
#         return "invalid"
# result = grade(-1)
# print(result)

# def is_prime(n):
#     if n<1:
#         return None
    
# result = is_prime()
# print(result)

def fizzbuzz(n):
    result = []
    for i in n:
        if i%3==0 and i%5==0:
            result.append("FizzBuzz")
        elif i%3 == 0:
            result.append("Fizz")
        elif i%5==0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result
result = fizzbuzz([1,2,3,4,5])
print(result)