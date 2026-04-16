def ishora(n):
    if n < 0: return -1
    elif n > 0: return 1
    else: return 0

# Sinov (ishora(a) + ishora(b))
a, b = -5, 10
print(f"Natija: {ishora(a) + ishora(b)}")