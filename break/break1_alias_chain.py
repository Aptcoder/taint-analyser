# correct: WARN — taint flows x → y → z → eval
x = input("num: ")
y = x
z = y
eval(z)