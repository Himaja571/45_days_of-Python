
a, b, c = 10, 3.14, 2 + 3j
print(type(a), type(b), type(c))
print(c.real, c.imag)         


print(10 > 5)                  
result = None
print(result, type(result))   


print(list(range(5)))          
print(list(range(2, 10, 2)))   
print(int(3.9))                
print(float(5))                
print(int("25") + 5)           
print(str(100) + "%")          
print(bool(0), bool(""), bool([]))     
print(bool(-1), bool("0"), bool([0])) 

x = 10
old = id(x)
x += 1
print(old == id(x))            

items = [1, 2]
old = id(items)
items.append(3)
print(old == id(items))       