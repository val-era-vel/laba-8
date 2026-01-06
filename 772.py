import os
with open('f1.py', 'w') as f:
    f.write('print("Hello world")' + ' ' * 39716) 
with open('input.txt', 'w') as f:
    f.write('123456')
filenames = ['f1.py', 'input.txt', '14.py']

for name in filenames:
    try:
        if not os.path.isfile(name):
            raise TypeError("not file")
    
        size = os.path.getsize(name)
        print(f"{name} {size} Bytes")
        
    except TypeError as e:
        print(f"TypeError: {e}")