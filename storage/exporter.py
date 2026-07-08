from storage.json_handler import JsonHandler
from storage.pickle_handler import PickleHandler



class DataExporter:


    def export(
        self,
        data,
        filename,
        format
    ):


        if format=="json":

            JsonHandler.save(
                data,
                filename
            )


        elif format=="pickle":

            PickleHandler.save(
                data,
                filename
            )


        else:

            raise ValueError(
                "Unknown format"
            )