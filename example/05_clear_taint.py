# expect: CLEAN line 8
'''
This is a clear taint. Example 5
'''

x = input("Enter a number: ")
x = "safe"
eval(x)