sozlar = ["men","salom","yo","dastur"]
top_uzunlikdagilar = filter(lambda x: len(x)%2 !=0,sozlar)
print(list(top_uzunlikdagilar))