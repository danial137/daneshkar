import json

from utils.context import FileManager



class JsonHandler:



    @staticmethod
    def save(data,filename):

        with FileManager(
            filename,
            "w"
        ) as file:

            json.dump(
                data,
                file,
                indent=4
            )




    @staticmethod
    def load(filename):

        with FileManager(
            filename,
            "r"
        ) as file:

            return json.load(file)