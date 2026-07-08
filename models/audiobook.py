from models.book import Book



class AudioBook(Book):


    def __init__(
        self,
        title,
        author,
        genre,
        pages,
        duration
    ):

        super().__init__(
            title,
            author,
            genre,
            pages
        )

        self.duration=duration



    def read(self,pages):

        print("Listening audiobook")

        super().read(pages)