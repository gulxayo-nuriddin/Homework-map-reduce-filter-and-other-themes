try :
    son = int(input("Son: "))
    print(10/son)
except (ZeroDivisionError,ValueError):
    print("Qiymatlar noto'g'ri")
except Exception as e:
    print(f"Xatolik:{e}")
else:
    print("Everything ok")
finally:
    print("Dastur tugadi")


    def calculator(a,b):
        if b == 0:
            raise ZeroDivisionError("2-son 0 bo'lmasligi kerak")
        if (not type (a) in [int,float]) or (not type(b) in [int,float]):
            raise ValueError("Faqat butun sonlar kerak")
        return a/b
    print(calculator(10.5,0))