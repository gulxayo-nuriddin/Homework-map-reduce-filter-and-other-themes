from functools import reduce 
sonlar = [1,2,3,4]

yigindi = reduce (lambda a,b: a+b,sonlar)
natija = yigindi ** 2
print(natija)