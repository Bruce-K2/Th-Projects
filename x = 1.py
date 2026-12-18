x = 1
a = float(x) # int to float
b = str(x) # int to string
c = complex(x) # int to complex
print('The value stored in a is',a, 'and its type is', type(a))
print('The value stored in b is',b, 'and its type is', type(b))
print('The value stored in c is',c, 'and its type is', type(c))
print("Random 'ahh' string I brewed to uptest and the different quotes in python")

f = "OniWinBinShi"
for p in f:
    print(p)

print (len(f))

g = """Supu moto ni tamu sana napenda kuikula na kuipika"""
print(g)
print("moto" in g)


e = 'Eating a hot meal on a cold day is refreshing'
if 'meeal' not in e:
    print("Food is deli")
