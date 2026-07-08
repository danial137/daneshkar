
from models.book import Book



class Ebook(Book):

    def __init__(
        self,
        title,
        author,
        genre,
        pages,
        file_size
    ):

        super().__init__(
            title,
            author,
            genre,
            pages
        )

        self.file_size=file_size



    def read(self,pages):

        print("Reading ebook")

        super().read(pages)