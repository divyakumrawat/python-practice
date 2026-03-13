def check(n):
    if n > 0:
        if n > 100:
            return "Large"
        return "Small"
    return "Negative"

print(check(50))
print(check(200))
print(check(-5))