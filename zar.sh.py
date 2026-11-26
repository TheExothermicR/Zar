#!/usr/bin/python3
import random
a=random.randint(1,6)
b=random.randint(1,6)
if a==6 and b==6:
	print("Dau cu zaru 6 6 ca mine nu se mai naste")
elif a==6 and b==5:
	print("Dau cu zaru 6 5 n-am nevoie de servici")
else: print(f'Dau cu zaru {a} {b}')
