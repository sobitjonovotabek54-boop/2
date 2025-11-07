('no6')
def numbers(son1: int,son2: int,son3: int,son4: int)->int:
    plus=(son1+son2+son3+son4)
    return plus
a,b,c,d=int(input("1-sonni kiriting")),int(input("2-sonni kiriting")),int(input("3-sonni kiriting")),int(input("4-sonni kiriting: "))
print(numbers(a,b,c,d))

('no7')
def text_uzunlik(text: str) -> int:
    return len(text)
text1=input("Text kiriting: ")
print(text_uzunlik(text1))


('no10')
def tekshiruvchi(n: int) -> bool:
    return n % 2 == 0
son=int(input('Son kiriting: '))
print(tekshiruvchi(son))

('no11')
def son_daraja(k:float):
    return k ** 2
son1=int(input('Son kiriting: '))
print(son_daraja(son1))

('no13')
def capitalized(x: str):
    return x.capitalize()
son2=input('Text kirit: ')
print(capitalized(son2))

('no14')
def max_value(d: dict):
    return max(d.values())
dict1={'Ism':'otabek','Yosh': "13", "Hobby": "futbol oynash"}
print(max_value(dict1))

('no15')
def saralangan_list(lst: list):
    return list(set(lst))
sonlar = [1, 2, 2, 3, 4, 4, 5]
print(saralangan_list(sonlar))

('no16')
def soz_sanash(text: str) -> int:
    words = text.split()
    return len(words)
matn="Salom Dunyo, men otabekman"
def avarage(raqam:list):
    return sum(raqam) and len(raqam)
sonlar = [10, 20, 30, 40]
print(avarage(sonlar))

('no18')
def get_one(sentences: str, sentence: str):
    return sentences + sentence
sentences="salom dunyo"
sentence="hayr dunyo"
print(get_one(sentences,sentence))

 
    


('no22')
def kesishma(lst1: list, lst2: list):
    return list(set(lst1).intersection(set(lst2)))
lst1=[12,34,32,12,65,56,344,55,33,86,56,55]
lst2=[12,55,34,789,33,56,44,55,23]
print(kesishma(lst1,lst2))

('no23')
def tub_son(p: int) -> bool:
    if p <= 1:
        return False
    for i in range(2, p):
        if p % i == 0:
            return False
    return True

print(tub_son(12))
print(tub_son(3))
print(tub_son(2))

('no25')
def ism_sorovchi(gap: str):
    return