from datetime import date



class ReadingLog:


    def __init__(
        self,
        pages,
        notes=""
    ):

        self.date=str(date.today())
        self.pages=pages
        self.notes=notes



    def to_dict(self):

        return {

            "date":self.date,
            "pages":self.pages,
            "notes":self.notes

        }