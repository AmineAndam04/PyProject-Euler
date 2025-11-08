import math

if __name__ == "__main__":
    n = 1000
    mul_3 = 3 * math.floor((n - 1) / 3) * (math.floor((n - 1) / 3) + 1) / 2
    mul_5 = 5 * math.floor((n - 1) / 5) * (math.floor((n - 1) / 5) + 1) / 2
    mul_15 = 15 * math.floor((n - 1) / 15) * (math.floor((n - 1) / 15) + 1) / 2
    sum_3_or_5 = mul_3 + mul_5 - mul_15
    print("algorithm:", sum_3_or_5)
    print("looping: :", sum(x for x in range(n) if (x % 3 == 0 or x % 5 == 0)))
