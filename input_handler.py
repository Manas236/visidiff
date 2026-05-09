import argparse
import os
import sys

def parse_arguments():
    """
    Parses command-line arguments for VisiDiff.

    This function sets up an ArgumentParser, defines all expected command-line
    arguments, and performs basic validation on file paths and argument values.
    If validation fails, it will print an error message and exit the program.

    Returns:
        argparse.Namespace: An object containing the parsed arguments,
                            e.g., args.file1, args.file2, args.context, etc.
    """
    parser = argparse.ArgumentParser(
        description="""VisiDiff: A command-line utility for visually comparing
two plain text files line by line. It provides an enhanced, human-readable
output by displaying the content of both files side-by-side directly in
the terminal, intelligently highlighting differences (additions, deletions,
and modifications) using distinct colors.""",
        formatter_class=argparse.RawTextHelpFormatter  # Preserve newlines in description
    )

    parser.add_argument(
        'file1',
        type=str,
        help="The path to the first text file for comparison (left side)."
    )
    parser.add_argument(
        'file2',
        type=str,
        help="The path to the second text file for comparison (right side)."
    )
    parser.add_argument(
        '-c', '--context',
        type=int,
        default=3,
        help="Number of context lines to show around differences. "
             "Default is 3 (similar to standard 'diff')."
    )
    parser.add_argument(
        '--no-color',
        action='store_true',
        help="Disable colored output in the terminal."
    )
    parser.add_argument(
        '-e', '--encoding',
        type=str,
        default='utf-8',
        help="Specify the character encoding for reading the files. "
             "Default is 'utf-8'."
    )
    parser.add_argument(
        '--wrap',
        action='store_true',
        help="Wrap long lines to fit the terminal width instead of truncating them."
    )
    parser.add_argument(
        '--width',
        type=int,
        default=None,
        help="Specify a fixed terminal width for output formatting. "
             "If not set, VisiDiff will try to detect the terminal width "
             "and adjust dynamically."
    )

    args = parser.parse_args()

    # --- Argument Validation ---
    _validate_file_path(parser, args.file1, "first")
    _validate_file_path(parser, args.file2, "second")

    if args.context < 0:
        parser.error("Context lines cannot be negative. Please provide a non-negative integer.")

    if args.width is not None and args.width <= 0:
        parser.error("Terminal width must be a positive integer.")

    return args

def _validate_file_path(parser: argparse.ArgumentParser, file_path: str, file_label: str):
    """
    Helper function to validate if a file path exists and is readable.
    If validation fails, it prints an error message using the parser's error
    method and exits the program.

    Args:
        parser (argparse.ArgumentParser): The ArgumentParser instance to use
                                          for reporting errors.
        file_path (str): The path to the file to validate.
        file_label (str): A descriptive label for the file (e.g., "first", "second")
                          used in error messages.
    """
    if not os.path.exists(file_path):
        parser.error(f"Error: The {file_label} file '{file_path}' does not exist.")
    if not os.path.isfile(file_path):
        parser.error(f"Error: The {file_label} path '{file_path}' is not a regular file. "
                     "VisiDiff compares regular text files.")
    if not os.access(file_path, os.R_OK):
        parser.error(f"Error: The {file_label} file '{file_path}' is not readable. "
                     "Please check file permissions.")

if __name__ == "__main__":
    # This block is for demonstrating the input_handler functionality
    # when run directly and will not be part of the final VisiDiff execution flow.
    # In a real application, main.py would call parse_arguments().

    # Create dummy files for testing
    with open("file_a.txt", "w") as f:
        f.write("Line 1 in A\nLine 2 in A\nLine 3 in A")
    with open("file_b.txt", "w") as f:
        f.write("Line 1 in B\nLine 2 in B\nLine 3 in B")

    print("--- Testing with valid arguments (default) ---")
    sys.argv = ['input_handler.py', 'file_a.txt', 'file_b.txt']
    try:
        args = parse_arguments()
        print(f"Parsed arguments: {args}")
    except SystemExit:
        print("Parsing failed as expected.")

    print("\n--- Testing with valid arguments (custom) ---")
    sys.argv = ['input_handler.py', '-c', '5', '--encoding', 'latin-1', 'file_a.txt', 'file_b.txt', '--wrap', '--width', '100']
    try:
        args = parse_arguments()
        print(f"Parsed arguments: {args}")
    except SystemExit:
        print("Parsing failed as expected.")

    print("\n--- Testing with --no-color ---")
    sys.argv = ['input_handler.py', '--no-color', 'file_a.txt', 'file_b.txt']
    try:
        args = parse_arguments()
        print(f"Parsed arguments: {args}")
    except SystemExit:
        print("Parsing failed as expected.")

    print("\n--- Testing with non-existent file1 ---")
    sys.argv = ['input_handler.py', 'non_existent_a.txt', 'file_b.txt']
    try:
        parse_arguments()
    except SystemExit:
        print("Caught expected error for non-existent file.")

    print("\n--- Testing with non-existent file2 ---")
    sys.argv = ['input_handler.py', 'file_a.txt', 'non_existent_b.txt']
    try:
        parse_arguments()
    except SystemExit:
        print("Caught expected error for non-existent file.")

    print("\n--- Testing with negative context ---")
    sys.argv = ['input_handler.py', '-c', '-1', 'file_a.txt', 'file_b.txt']
    try:
        parse_arguments()
    except SystemExit:
        print("Caught expected error for negative context.")

    print("\n--- Testing with width <= 0 ---")
    sys.argv = ['input_handler.py', '--width', '0', 'file_a.txt', 'file_b.txt']
    try:
        parse_arguments()
    except SystemExit:
        print("Caught expected error for non-positive width.")


    # Clean up dummy files
    os.remove("file_a.txt")
    os.remove("file_b.txt")