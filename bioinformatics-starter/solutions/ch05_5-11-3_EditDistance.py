import sys
from lib.dp import lcs_back_track

# Please do not remove package declarations because these are used by the autograder.

# Insert your edit_distance function here, along with any subroutines you need
def edit_distance(s: str, t: str) -> float:
    """
    Calculate the edit distance between two strings.
    """
    lcs,_ = lcs_back_track(s, t, 0, 1, 1)
    return -lcs
