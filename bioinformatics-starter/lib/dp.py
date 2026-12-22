def lcs_back_track(v: str, w: str)->list[list[str]]:
    len_v = len(v) + 1
    len_w = len(w) + 1
    backtrack: list[list[str]] = [["" for _ in range(len_w)] for _ in range(len_v)]
    s: list[list[int]] = [[0 for _ in range(len_w)] for _ in range(len_v)]
    for i in range(1,len_v):
        for j in range(1,len_w):
            match = 0
            if v[i-1] == w[j-1]:
                match = 1
            s[i][j] = max([s[i-1][j], s[i][j-1], s[i-1][j-1] + match])
            if s[i][j] == s[i-1][j]:
                backtrack[i][j] = "|"
            elif s[i][j] == s[i][j-1]:
                backtrack[i][j] = "-"
            elif s[i][j] == s[i-1][j-1] + match:
                backtrack[i][j] = "\\"
    return backtrack

def output_lcs(backtrack: list[list[str]], v:str, i:int, j:int) -> str:
    if i == 0 or j == 0:
       return ""
    if backtrack[i][j] == "|":
        return output_lcs(backtrack, v, i-1, j)
    elif backtrack[i][j] == "-":
        return output_lcs(backtrack, v, i, j-1)
    else:
        return output_lcs(backtrack, v, i-1, j-1) + v[i-1]