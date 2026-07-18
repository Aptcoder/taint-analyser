# expect: WARN line 15
'''
This is a taint branch. Example 6
'''

hi = 6

if hi % 2 == 0:
    # expect clean
    x = "safe"
else:
    # expect tainted
    x = input("Enter a number: ")

print(eval(x))