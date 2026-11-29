f = open("day1data.txt", mode="r") # type: ignore
from math import floor

inputText = []

for i in f: # type: ignore
	if i != "\n":
		inputText.append(int(i))

def f(x):
	f = floor(x/3)-2
	if f > 0:
		return f
	else:
		return x


biglist = [[f(x)] for x in inputText]
print(biglist)

def recur(inlist):
	if f(inlist[-1]) <= 0:
		print(inlist)
		return(inlist)
	else:
		inlist.append(f(inlist[-1]))
		return recur(inlist)

outlist = []
for item in biglist:
	outlist.append(sum(recur(item)))
	
print(sum(outlist))
