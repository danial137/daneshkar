class FileManager:


    def __init__(self,filename,mode):

        self.filename=filename
        self.mode=mode



    def __enter__(self):

        self.file=open(
            self.filename,
            self.mode,
            encoding="utf-8"
        )

        return self.file



    def __exit__(
        self,
        exc_type,
        exc,
        tb
    ):

        self.file.close()