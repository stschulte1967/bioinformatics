import sys

# Please do not remove package declarations because these are used by the autograder.

# Insert your longest_path_length function here, along with any subroutines you need
def longest_path_length(n: int, m: int, down: list[list[int]], right: list[list[int]]) -> int:
    """
    Calculate the longest path length in a rectangular grid.
    """
    s: list[list[int]] = [[-1 for _ in range(m+1)] for _ in range(n+1)]
    s[0][0] = 0
    for i in range(1,n+1):
        s[i][0] = s[i-1][0] + down[i-1][0]
    for j in range(1,m+1):
        s[0][j] = s[0][j-1] + right[0][j-1]
    for i in range(1,n+1):
        for j in range(1,m+1):
            s[i][j] = max([s[i - 1][j] + down[i-1][j], s[i][j - 1] + right[i][j-1]])

    return s[n][m]  # Implement the function logic here

