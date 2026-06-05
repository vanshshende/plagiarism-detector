# file_reader.py
# -----------------------------------------
# Reads text files for plagiarism detection
# -----------------------------------------

def read_document(file_path):
    """
    Reads the contents of a text file.

    Parameters:
        file_path (str): Path to the text file

    Returns:
        str: Content of the file
    """

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        return content

    except FileNotFoundError:
        print(f"Error: File not found -> {file_path}")
        return ""

    except Exception as error:
        print(f"Error reading file: {error}")
        return ""


def document_exists(file_path):
    """
    Checks whether a document exists and can be opened.

    Parameters:
        file_path (str): Path to file

    Returns:
        bool
    """

    try:
        with open(file_path, "r", encoding="utf-8"):
            return True

    except:
        return False