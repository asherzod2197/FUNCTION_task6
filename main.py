# 1
def kvadrat(n):
    return n ** 2

# 2
def qoshish(a, b):
    return a + b

# 3
def faktorial(n):
    if n == 0:
        return 1
    return n * faktorial(n - 1)

# 4
def juft_toq(n):
    return "Juft" if n % 2 == 0 else "Toq"

# 5
def tub_son(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# 6
def eng_katta_uch(a, b, c):
    return max(a, b, c)

# 7
def teskari(s):
    return s[::-1]

# 8
def unlilar_soni(s):
    return sum(1 for c in s.lower() if c in "aeiouaoui")

# 9
def palindrom(s):
    return s == s[::-1]

# 10
def ortacha(lst):
    return sum(lst) / len(lst)

print(kvadrat(5))
print(qoshish(3, 4))
print(faktorial(5))
print(juft_toq(7))
print(tub_son(11))
print(eng_katta_uch(3, 7, 5))
print(teskari("salom"))
print(unlilar_soni("salom dunyo"))
print(palindrom("level"))
print(ortacha([1, 2, 3, 4, 5]))
