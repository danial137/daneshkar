from exceptions.errors import *
from utils.decorators import log_action



class ReadingTracker:



    def __init__(self):

        self.books=[]




    @log_action
    def add_book(self,book):

        self.books.append(book)





    def find_book(self,title):

        for book in self.books:

            if book.title==title:
                return book


        raise BookNotFoundError(
            "Book not found"
        )




    def add_reading(
        self,
        title,
        log
    ):

        book=self.find_book(title)


        if log.pages<=0:

            raise InvalidLogError()


        book.add_log(log)