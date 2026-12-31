
a = 10
b = 3.14
c = 2 + 3j
d = True
e = None
f = range(5)
print(type(a))
print(type(b))   
print(type(c))    
print(type(d))   
print(type(e))   
print(type(f))   

x = float(input("Enter first decimal: "))
y = float(input("Enter second decimal: "))
print("Sum:", int(x + y))


print(list(range(2, 21, 2)))


value = input("Enter anything: ")
print(bool(value))


word = "Py"
old_id = id(word)
word += "thon"
print(word)                 
print(old_id == id(word))