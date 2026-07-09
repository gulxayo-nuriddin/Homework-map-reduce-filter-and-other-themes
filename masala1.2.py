from functools import reduce
s= [1,2,3,4,5]
eng_katta = reduce(lambda a,b:a if a>b else b,s)
print(eng_katta)