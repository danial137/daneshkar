class ProgressManager:



    @staticmethod
    def report(books):


        result=[]


        for book in books:

            result.append(
                f"{book.title} "
                f"{book.progress}%"
            )


        return result