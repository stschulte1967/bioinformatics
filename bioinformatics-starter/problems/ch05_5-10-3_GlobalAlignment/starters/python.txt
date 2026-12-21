import sys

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
    return (0.0, "", "")  # Implement the function logic here
