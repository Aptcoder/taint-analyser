# correct: CLEAN — sanitize() removes the taint, so eval is safe
def sanitize(s):
    return "safe_constant"

x = input("num: ")
x = sanitize(x)
eval(x)