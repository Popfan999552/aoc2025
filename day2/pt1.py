from sympy import divisors

def func(i):
	n=str(i)
	length=len(n)
	for a in divisors(length):
		b=length//a
		for j in range(a-1):
			if (n[b*j:b*(j+1)] == n[b*(j+1):b*(j+2)] or n[0]==0):
				if j==a-2:return True
				continue
			else:break	
	return False	

with open('/home/bli/aoc2025/day2/input.txt','r') as file:
	input=file.read().split(',')
	s=0
	for line in input:
		f,l=line.split('-')
		for i in range(int(f),int(l)+1):
			if func(i): 
				s+=i
	print(s)
		
			

