import sys
from lib.dp import lcs_back_track, output_alignments

# Please do not remove package declarations because these are used by the autograder.

# Insert your global_alignment function here, along with any subroutines you need
def global_alignment(match_reward: float, mismatch_penalty: float, indel_penalty: float,
                     s: str, t: str) -> tuple[float, str, str]:
    """
    Compute the global alignment of two strings based on given rewards and penalties.

    Args:
    match_reward (float): The reward for a match between two characters.
    mismatch_penalty (float): The penalty for a mismatch between two characters.
    indel_penalty (float): The penalty for an insertion or deletion.
    s (str): The first string.
    t (str): The second string.

    Returns:
    tuple[float, str, str]: A tuple containing the alignment score and the aligned strings.
    """
    lcs,backtrack = lcs_back_track(s, t, match_reward, mismatch_penalty, indel_penalty)
    align_s, align_t = output_alignments(backtrack, s, t, len(s), len(t))

    return (lcs, align_s, align_t)  # Implement the function logic here
