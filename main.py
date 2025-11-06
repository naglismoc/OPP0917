import random

from Author import Author
from library.Autorius import Autorius
from library.Knyga import Knyga
from mmorpg.Elf import Elf

autorius = Author()
print(autorius)
autorius.name = "Jurgis"
autorius.surname = "Petanskas"
autorius.birth_year = 1998
print(autorius)


autorius2 = Author("Naglis", "Mockevičius",1996)
print(autorius2)
print(autorius2.initials())
print(autorius.initials())
print(autorius2.age())
print(autorius.age())

Author.class_description()

elfas = Elf()

elfas.make_a_sound()


knyga = Knyga("Rozes","romanas",126,16)
knyga2 = Knyga("Jazminai", "romanas",156,16)
print(knyga2)

autorius = Autorius("Agota","Damasiene")

autorius.books.append(knyga)
autorius.books.append(knyga2)

for book in autorius.books:
    print(book.title)

print(knyga.price_per_page())
print(knyga2.price_per_page())

knygos = []
knygos.append(knyga)
knygos.append(knyga2)