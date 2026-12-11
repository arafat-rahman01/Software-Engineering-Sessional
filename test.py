def is_even(n):
    return n%2==0
test_case = [(4,True),(7,False),(0,True),(-2,True),(-5,False)]

print("Input Expected Actual Result")

for val,expected in test_case:
        actual = is_even(val)
        result = "PASS" if actual == expected else "FAIL"
        print(f"{val:<6} {str(expected):<9} {str(actual):7} {result} ")