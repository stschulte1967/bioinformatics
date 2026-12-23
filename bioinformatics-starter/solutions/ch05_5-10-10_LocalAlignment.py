import sys
from lib.dp import local_lcs_back_track, output_alignments_iter

# Please do not remove package declarations because these are used by the autograder.

# Insert your local_alignment function here, along with any subroutines you need
def local_alignment(match_reward: float, mismatch_penalty: float, indel_penalty: float,
                    s: str, t: str) -> tuple[float, str, str]:
    """
    Compute the local alignment of two strings based on match reward, mismatch penalty, and indel penalty.
    """
    lcs,backtrack,i,j = local_lcs_back_track(s, t, match_reward, mismatch_penalty, indel_penalty)
    align_s, align_t = output_alignments_iter(backtrack, s, t, i, j)

    return (lcs, align_s, align_t)  # Implement the function logic here
