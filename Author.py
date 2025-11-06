import datetime


class Author(object):
    def __init__(self, name="", surname="", birth_year=0): # konstruktorius
        self.name = name
        self.surname = surname
        self.birth_year = birth_year

    def __str__(self): #vadinamasis toString metodas. jis apsprendzia kaip atrodys objektas kai spausdinsime.
        return f"Autorius {self.name} {self.surname} {self.birth_year} gimimo."

    def initials(self):
        return (self.name[0] + self.surname[0]).upper()

    def age(self):
        return datetime.datetime.now().year - self.birth_year

    @staticmethod
    def class_description():
        print("Si klase yra skirta kurti autoriu objektams")