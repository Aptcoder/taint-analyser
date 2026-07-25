# expect: WARN — tainted arg through a non-sink call into a sink
x = input("num: ")
eval(str(x))