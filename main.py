from models.book import Book
from models.ebook import Ebook
from models.audiobook import AudioBook

from models.reading_log import ReadingLog

from services.reading_tracker import ReadingTracker
from services.progress_manager import ProgressManager

from storage.exporter import DataExporter
from storage.json_handler import JsonHandler

import config.logger



tracker=ReadingTracker()



def menu():


    while True:


        print("""
📚 BookBuddy

1.Add Book
2.View Books
3.Log Reading
4.Progress
5.Export
6.Import
7.Exit
""")


        choice=input(
            "Choice:"
        )



        if choice=="1":


            title=input("Title:")
            author=input("Author:")
            genre=input("Genre:")
            pages=int(
                input("Pages:")
            )


            book=Book(
                title,
                author,
                genre,
                pages
            )


            tracker.add_book(book)


            print(
                "Book added"
            )



        elif choice=="2":


            for b in tracker.books:

                print(
                    b.title,
                    b.author,
                    b.progress
                )



        elif choice=="3":


            title=input(
                "Book:"
            )


            pages=int(
                input("Pages:")
            )


            note=input(
                "Note:"
            )


            log=ReadingLog(
                pages,
                note
            )


            tracker.add_reading(
                title,
                log
            )



        elif choice=="4":


            data=ProgressManager.report(
                tracker.books
            )


            for item in data:

                print(item)



        elif choice=="5":


            data=[
                b.to_dict()
                for b in tracker.books
            ]


            exporter=DataExporter()


            exporter.export(
                data,
                "books.json",
                "json"
            )


            print(
                "Exported"
            )



        elif choice=="6":


            data=JsonHandler.load(
                "books.json"
            )


            for item in data:

                tracker.add_book(
                    Book.from_dict(item)
                )


            print(
                "Imported"
            )



        elif choice=="7":

            break




menu()