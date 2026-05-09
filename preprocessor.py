import os
from typing import List

def preprocess_file(
    file_path: str,
    ignore_whitespace: bool = False,
    ignore_blank_lines: bool = False,
    ignore_case: bool = False
) -> List[str]:
    """
    Reads a file and preprocesses its content based on specified options.

    This function aims to provide flexible input preparation for text file
    comparison, allowing users to fine-tune how lines are treated before
    being passed to a diffing algorithm.

    Args:
        file_path (str): The path to the input file.
        ignore_whitespace (bool): If True, normalizes all sequences of whitespace
                                  (spaces, tabs) within each line to a single space,
                                  and strips leading/trailing whitespace.
                                  Effectively treats "  hello   world  " as "hello world".
        ignore_blank_lines (bool): If True, completely empty lines or lines that
                                   become empty after other preprocessing steps
                                   (like whitespace normalization) are removed.
        ignore_case (bool): If True, converts each line to its lowercase equivalent
                            before comparison.

    Returns:
        List[str]: A list of preprocessed lines from the file. Each line in the
                   list will have its original line ending stripped.

    Raises:
        FileNotFoundError: If the specified file does not exist.
        IOError: If the path is not a file or an error occurs during file reading
                 or decoding.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    if not os.path.isfile(file_path):
        raise IOError(f"Path is not a file: {file_path}")

    preprocessed_lines: List[str] = []
    try:
        # Use 'utf-8' with 'errors='replace'' for broad compatibility with plain text files.
        # This will replace un-decodable bytes with a replacement character,
        # preventing crashes for files with mixed encodings or binary content.
        with open(file_path, 'r', encoding='utf-8', errors='replace') as f:
            for line in f:
                # Always strip original line endings (CRLF, LF, CR) for consistent processing.
                # This ensures that files from different OS environments are compared fairly.
                processed_line = line.rstrip('\n\r')

                # Apply ignore_whitespace: normalize internal whitespace and strip leading/trailing.
                # Using split() with no arguments handles all whitespace sequences (spaces, tabs, newlines)
                # and removes empty strings, then join with a single space. Finally, strip any leading/trailing
                # whitespace that might remain if the line was originally just whitespace.
                if ignore_whitespace:
                    processed_line = ' '.join(processed_line.split()).strip()

                # Apply ignore_case: convert the line to lowercase.
                if ignore_case:
                    processed_line = processed_line.lower()

                # Apply ignore_blank_lines: check if the line is empty *after* other processing.
                # This correctly handles cases where a line like "   " becomes empty due to
                # ignore_whitespace.
                if ignore_blank_lines and not processed_line:
                    continue  # Skip this line if it's blank or became blank

                preprocessed_lines.append(processed_line)

    except UnicodeDecodeError as e:
        # Catch explicit UnicodeDecodeError, although 'errors='replace'' should prevent most.
        # This can still occur in some very specific or unusual encoding scenarios.
        raise IOError(f"Failed to decode file '{file_path}' with UTF-8: {e}. "
                      "The file might be using a very specific or incorrect encoding.") from e
    except Exception as e:
        # Catch any other unexpected I/O errors during file processing.
        raise IOError(f"An unexpected error occurred while reading or processing file '{file_path}': {e}") from e

    return preprocessed_lines