# expect: WARN line 15
'''
This is a taint branch. Example 6
'''

hi = 6

if hi % 2 == 0:
    # expect tainted
    x = input("Enter a number: ")
else:
    # expect clean
    x = "safe"

print(eval(x))