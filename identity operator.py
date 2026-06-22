ko = 98
if (type (ko) is int):
    print ("ko is a integer.")
tys = 99.9
if type (tys) is float:
    print ("TYS is a decimal.")
pl = [103]
jok = [103]
if (pl is jok):
    print ("These 2 variables have the same identity.")
else: print ("They are not the same.")
wer = 90
if (wer is not pl):
    print ("This is a true statement.")
else: print ("This is not true.")