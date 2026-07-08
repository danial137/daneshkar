from datetime import date
from typing import List
from abc import ABC, abstractmethod


class Readable(ABC):

    @abstractmethod
    def read(self, pages:int):
        pass



class Book(Readable):

    total_books = 0


    def __init__(
        self,
        title:str,
        author:str,
        genre:str,
        pages:int
    ):

        if not self.validate_book(pages):
            raise ValueError("Invalid pages")


        self.title = title
        self.author = author
        self.genre = genre
        self.pages = pages
        self.date_added = str(date.today())

        self.__read_pages = 0   # name mangling

        self.logs = []

        Book.total_books += 1



    @property
    def progress(self):

        return round(
            (self.__read_pages / self.pages) * 100,
            2
        )


    def read(self,pages:int):

        self.__read_pages += pages

        if self.__read_pages > self.pages:
            self.__read_pages = self.pages



    def add_log(self,log):

        self.logs.append(log)
        self.read(log.pages)



    @classmethod
    def from_dict(cls,data):

        return cls(
            data["title"],
            data["author"],
            data["genre"],
            data["pages"]
        )



    @staticmethod
    def validate_book(pages):

        return pages > 0



    def to_dict(self):

        return {

            "title":self.title,
            "author":self.author,
            "genre":self.genre,
            "pages":self.pages,
            "progress":self.progress,
            "date":self.date_added

        }