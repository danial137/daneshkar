import pickle



class PickleHandler:


    @staticmethod
    def save(data,filename):

        with open(
            filename,
            "wb"
        ) as file:

            pickle.dump(
                data,
                file
            )



    @staticmethod
    def load(filename):

        with open(
            filename,
            "rb"
        ) as file:

            return pickle.load(file)