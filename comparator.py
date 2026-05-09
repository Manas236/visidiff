from typing import List, Optional, Tuple, NamedTuple

class ComparisonLine(NamedTuple):
    """
    Represents a single logical line in the side-by-side comparison output.

    Attributes:
        change_type (str): The overall type of change for this line.
                           Possible values: 'equal', 'deleted', 'added', 'modified'.
        line_a (Optional[str]): The content of the line from file A, if present.
                                 None if the line was added in file B.
        line_b (Optional[str]): The content of the line from file B, if present.
                                 None if the line was deleted from file A.
        line_num_a (Optional[int]): The 1-indexed line number in file A, if present.
                                      None if the line was added in file B.
        line_num_b (Optional[int]): The 1-indexed line number in file B, if present.
                                      None if the line was deleted from file A.
        diff_segments_a (Optional[List[Tuple[str, str]]]): For 'modified' lines,
                                                            a list of (change_type, text_segment) tuples
                                                            describing character-level differences in line_a.
                                                            'change_type' can be 'equal', 'deleted', 'added'.
                                                            None for 'equal', 'deleted', 'added' line types.
        diff_segments_b (Optional[List[Tuple[str, str]]]): Similar to diff_segments_a, but for line_b.
                                                            None for 'equal', 'deleted', 'added' line types.
    """
    change_type: str
    line_a: Optional[str]
    line_b: Optional[str]
    line_num_a: Optional[int]
    line_num_b: Optional[int]
    diff_segments_a: Optional[List[Tuple[str, str]]] = None
    diff_segments_b: Optional[List[Tuple[str, str]]] = None


def _get_lcs_atomic_ops(seq1: List[str], seq2: List[str]) -> List[Tuple[str, Optional[str], Optional[str], Optional[int], Optional[int]]]:
    """
    Performs a Longest Common Subsequence (LCS) algorithm to find the atomic
    differences between two sequences.

    Returns a list of atomic operations:
    - ('equal', val_a, val_b, idx_a, idx_b)
    - ('deleted', val_a, None, idx_a, None)
    - ('added', None, val_b, None, idx_b)

    Args:
        seq1 (List[str]): The first sequence (e.g., list of lines or characters).
        seq2 (List[str]): The second sequence.

    Returns:
        List[Tuple[str, Optional[str], Optional[str], Optional[int], Optional[int]]]:
        A list of atomic change tuples.
    """
    len1, len2 = len(seq1), len(seq2)
    
    # dp[i][j] stores the length of the LCS of seq1[:i] and seq2[:j]
    dp = [[0] * (len2 + 1) for _ in range(len1 + 1)]

    for i in range(1, len1 + 1):
        for j in range(1, len2 + 1):
            if seq1[i-1] == seq2[j-1]:
                dp[i][j] = 1 + dp[i-1][j-1]
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    atomic_ops: List[Tuple[str, Optional[str], Optional[str], Optional[int], Optional[int]]] = []
    i, j = len1, len2

    # Backtrack through the DP table to reconstruct the atomic operations
    while i > 0 or j > 0:
        if i > 0 and j > 0 and seq1[i-1] == seq2[j-1]:
            # Common element found (diagonal move in DP table)
            atomic_ops.append(('equal', seq1[i-1], seq2[j-1], i-1, j-1))
            i -= 1
            j -= 1
        elif i > 0 and (j == 0 or dp[i-1][j] >= dp[i][j-1]):
            # Deletion from seq1 (move up in DP table, or j exhausted)
            atomic_ops.append(('deleted', seq1[i-1], None, i-1, None))
            i -= 1
        else: # j > 0 and (i == 0 or dp[i-1][j] < dp[i][j-1])
            # Insertion into seq2 (move left in DP table, or i exhausted)
            atomic_ops.append(('added', None, seq2[j-1], None, j-1))
            j -= 1
            
    atomic_ops.reverse() # Operations were generated in reverse, so reverse them to get forward order
    return atomic_ops


def _diff_chars(text_a: str, text_b: str) -> Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]:
    """
    Performs character-level comparison between two strings using the LCS algorithm.

    Args:
        text_a (str): The first string (from file A).
        text_b (str): The second string (from file B).

    Returns:
        Tuple[List[Tuple[str, str]], List[Tuple[str, str]]]: A tuple containing two lists.
        Each list consists of (change_type, segment_text) tuples, describing the
        character-level differences for text_a and text_b respectively.
        'change_type' can be 'equal', 'deleted', 'added'.
    """
    # Treat strings as sequences of characters
    chars_a = list(text_a)
    chars_b = list(text_b)

    # Use the LCS atomic operations function for character-level diff
    atomic_char_ops = _get_lcs_atomic_ops(chars_a, chars_b)

    segments_a: List[Tuple[str, str]] = []
    segments_b: List[Tuple[str, str]] = []

    for op_type, val_a, val_b, _, _ in atomic_char_ops:
        if op_type == 'equal':
            segments_a.append(('equal', val_a))
            segments_b.append(('equal', val_b))
        elif op_type == 'deleted':
            segments_a.append(('deleted', val_a))
        elif op_type == 'added':
            segments_b.append(('added', val_b))
    return segments_a, segments_b


def compare_files_lines(lines_a: List[str], lines_b: List[str]) -> List[ComparisonLine]:
    """
    Compares two lists of lines (representing file content) and returns a structured
    list of ComparisonLine objects, suitable for side-by-side display.
    Includes character-level differences for lines identified as 'modified'.

    Args:
        lines_a (List[str]): A list of strings, where each string is a line from the first file.
                             Lines are assumed to be without trailing newline characters if
                             character-level diff accuracy is desired without considering newlines.
        lines_b (List[str]): A list of strings, where each string is a line from the second file.

    Returns:
        List[ComparisonLine]: A list of ComparisonLine objects, each representing a
                              logical row in the side-by-side comparison.
    """
    atomic_line_ops = _get_lcs_atomic_ops(lines_a, lines_b)
    result: List[ComparisonLine] = []

    k = 0
    while k < len(atomic_line_ops):
        op_type, val_a, val_b, idx_a, idx_b = atomic_line_ops[k]

        if op_type == 'equal':
            result.append(ComparisonLine(
                change_type='equal',
                line_a=val_a,
                line_b=val_b,
                line_num_a=idx_a + 1,  # 1-indexed line number
                line_num_b=idx_b + 1,  # 1-indexed line number
                diff_segments_a=None,
                diff_segments_b=None
            ))
            k += 1
        else: # This block handles 'deleted' and 'added' operations, grouping them into 'modified'
              # ComparisonLines where appropriate, or standalone deleted/added lines.
            
            current_deleted_lines_info = [] # Stores (line_content, line_num_a)
            current_added_lines_info = []   # Stores (line_content, line_num_b)
            
            # Accumulate all consecutive 'deleted' and 'added' operations
            temp_k = k
            while temp_k < len(atomic_line_ops):
                current_op_type, current_val_a, current_val_b, current_idx_a, current_idx_b = atomic_line_ops[temp_k]
                
                if current_op_type == 'deleted':
                    current_deleted_lines_info.append((current_val_a, current_idx_a + 1))
                    temp_k += 1
                elif current_op_type == 'added':
                    current_added_lines_info.append((current_val_b, current_idx_b + 1))
                    temp_k += 1
                else: # An 'equal' operation or end of list marks the end of the current modified block
                    break
            
            k = temp_k # Advance the main loop pointer past the processed block
            
            # Now, `current_deleted_lines_info` and `current_added_lines_info` contain
            # all lines that constitute this logical 'modified' block.
            # We pair them up for display, padding with None for shorter sequences.
            max_len_block = max(len(current_deleted_lines_info), len(current_added_lines_info))

            for block_offset in range(max_len_block):
                line_a_content: Optional[str] = None
                line_b_content: Optional[str] = None
                line_num_a_val: Optional[int] = None
                line_num_b_val: Optional[int] = None
                segments_a: Optional[List[Tuple[str, str]]] = None
                segments_b: Optional[List[Tuple[str, str]]] = None

                if block_offset < len(current_deleted_lines_info):
                    line_a_content, line_num_a_val = current_deleted_lines_info[block_offset]
                if block_offset < len(current_added_lines_info):
                    line_b_content, line_num_b_val = current_added_lines_info[block_offset]

                # Perform character-level diff only if both line contents are present
                # and different. If one is None, it's a pure deletion/addition within
                # the modified block.
                if line_a_content is not None and line_b_content is not None and line_a_content != line_b_content:
                    segments_a, segments_b = _diff_chars(line_a_content, line_b_content)

                result.append(ComparisonLine(
                    change_type='modified', # Mark as 'modified' to group deleted/added lines in a block
                    line_a=line_a_content,
                    line_b=line_b_content,
                    line_num_a=line_num_a_val,
                    line_num_b=line_num_b_val,
                    diff_segments_a=segments_a,
                    diff_segments_b=segments_b
                ))
    return result