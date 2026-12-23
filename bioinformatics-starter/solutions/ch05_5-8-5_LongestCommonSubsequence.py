import sys
from lib.dp import lcs_back_track, output_lcs

# Please do not remove package declarations because these are used by the autograder.

sys.setrecursionlimit(10000) # Don't delete! This line is useful to ensure you have sufficient "recursion depth" to store the recursive calls needed for this problem.

# Insert your longest_common_subsequence function here, along with any subroutines you need
def longest_common_subsequence(s: str, t: str) -> str:
    """
    Calculate the longest common subsequence of two strings.
    """
    return  output_lcs(lcs_back_track(s,t)[1],s, len(s), len(t)) # Implement the function logic here
