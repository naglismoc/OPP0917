
class Knyga():
    def __init__(self,title="",genre="",pages=0, price=0):
        self.title = title
        self.genre = genre
        self.pages = pages
        self.price = price

    def __str__(self):
        return f"Title: {self.title}, Genre: {self.genre}, Pages: {self.pages}, Price: {self.price}€"

    def price_per_page(self):
        return self.price / self.pages