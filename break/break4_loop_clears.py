# correct: this is genuinely ambiguous — a loop may run 0 times
x = input("num: ")
for i in []:
    x = "safe"
eval(x)