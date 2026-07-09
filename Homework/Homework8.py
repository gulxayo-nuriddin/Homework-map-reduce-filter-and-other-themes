sonlar = [-4,2,-1,6,3,8]
saralangan = filter (lambda x: x>0 and x%2 == 0,sonlar)
print(list(saralangan))