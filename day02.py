# def celsius_to_fahrenheit(c):
#     return c* (9/5)+32 
# assert celsius_to_fahrenheit(100) 

# def is_even(n):
#     return n%2 == 0 
# assert is_even(10) 
# def max_of_three(a, b, c):
#     largest = a
#     if b>largest:
#         return b
#     elif c>largest:
#         return c
#     else:
#         return a
# assert max_of_three(4, 9, 2) 
# assert max_of_three(5, 5, 2) 


# def calculate_bill(amount, tip_percent=10, people=1):
#     total = 0
#     total = amount+amount*tip_percent/100
#     return round(total/people ,2)
# assert calculate_bill(1000) == 1100.0
# assert calculate_bill(1000, 20, 4)


# def grade(marks):
#     if marks<0 and marks>100:
#         return "invalid"
#     elif marks >=90:
#         return "A"
#     elif marks>=80:
#         return "B"
#     elif marks>=70:
#         return "C"
#     elif marks>=60:
#         return "D"
#     else:
#         return "F"
# assert grade(85) == "B" and grade(101)  

# def fizzbuzz(n):
#     result = []
#     for i in range(1,n+1):
#         if i%3==0 and i%5==0:
#             result.append("FizzBuzz")
#         elif i%3 == 0:
#             result.append("Fizz")
#         elif i%5==0:
#             result.append("Buzz")
#         else:
#             result.append(str(i))
#     return result
# assert fizzbuzz(5)
# print("All tests passed!")

def is_leap_year(year):
    return (year%4 == 0 and year % 100 != 0) or year%400 == 0
result = is_leap_year(1900)
print(result)
