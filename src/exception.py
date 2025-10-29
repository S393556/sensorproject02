import sys
import traceback

def error_message_deatails(error, error_detail: sys):
    """
    Creates a detailed error message with filename, line number and the error message.
    """
    _, _, exc_tb = error_detail.exc_info()  # gets the traceback object
    if exc_tb is not None:
        last_tb = traceback.extract_tb(exc_tb)[-1]  # gets the last frame
        file_name = last_tb.filename
        line_number = last_tb.lineno
        error_message = f"Error occurred in script: {file_name} at line: {line_number} | Message: {str(error)}"
    else:
        error_message = str(error)
    return error_message


class CustomException(Exception):
    def __init__(self, error_message, error_detail: sys):
        """
        Initializes the custom exception with detailed error message.
        """
        super().__init__(error_message)
        self.error_message = error_message_deatails(error_message, error_detail=error_detail)

    def __str__(self):
        return self.error_message
