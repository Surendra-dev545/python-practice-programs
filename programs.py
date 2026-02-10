# Python Practice Programs

# 1. Even or Odd
num = 10
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 2. Reverse a string
text = "Surendra"
print(text[::-1])

# 3. Count vowels
vowels = "aeiou"
count = 0
for ch in text.lower():
    if ch in vowels:
        count += 1
print("Vowels:", count)

# 4. Fibonacci series
a, b = 0, 1
for i in range(10):
    print(a)
    a, b = b, a + b
