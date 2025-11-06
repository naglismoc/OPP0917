
class Autorius():
    def __init__(self, name="", surname="", books=None):
        self.name = name
        self.surname = surname
        self.books = books if books is not None else []