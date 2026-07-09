sozlar = ["ali","jasur","iqbol","bek"]
katta_harflar = map(lambda x: x.upper(),sozlar)
saralanganlar = filter(lambda x: len(x)>4,katta_harflar)
print(list(saralanganlar))