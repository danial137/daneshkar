import logging
import time
import functools


def log_action(func):

    @functools.wraps(func)
    def wrapper(*args,**kwargs):

        logging.info(
            f"Running {func.__name__}"
        )

        result = func(*args,**kwargs)

        logging.info(
            f"Finished {func.__name__}"
        )

        return result

    return wrapper




def retry(times=3):

    def decorator(func):

        @functools.wraps(func)
        def wrapper(*args,**kwargs):

            for i in range(times):

                try:
                    return func(*args,**kwargs)

                except Exception as e:

                    print(
                        f"Retry {i+1}"
                    )

                    time.sleep(1)


            raise Exception(
                "Operation failed"
            )

        return wrapper

    return decorator