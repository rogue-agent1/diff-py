def lcs_table(a, b):
    m, n = len(a), len(b)
    dp = [[0]*(n+1) for _ in range(m+1)]
    for i in range(1, m+1):
        for j in range(1, n+1):
            if a[i-1] == b[j-1]: dp[i][j] = dp[i-1][j-1] + 1
            else: dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp
def diff(a_lines, b_lines):
    dp = lcs_table(a_lines, b_lines)
    result = []; i, j = len(a_lines), len(b_lines)
    while i > 0 or j > 0:
        if i > 0 and j > 0 and a_lines[i-1] == b_lines[j-1]:
            result.append((" ", a_lines[i-1])); i -= 1; j -= 1
        elif j > 0 and (i == 0 or dp[i][j-1] >= dp[i-1][j]):
            result.append(("+", b_lines[j-1])); j -= 1
        else:
            result.append(("-", a_lines[i-1])); i -= 1
    return list(reversed(result))
def unified_diff(a, b, a_name="a", b_name="b"):
    lines = [f"--- {a_name}", f"+++ {b_name}"]
    d = diff(a.split("\n"), b.split("\n"))
    for op, line in d: lines.append(f"{op}{line}")
    return "\n".join(lines)
def demo():
    a = "hello\nworld\nfoo\nbar"
    b = "hello\nearth\nfoo\nbaz\nqux"
    print(unified_diff(a, b))
    d = diff(a.split("\n"), b.split("\n"))
    adds = sum(1 for op, _ in d if op == "+")
    dels = sum(1 for op, _ in d if op == "-")
    print(f"\n+{adds} -{dels} changes")
if __name__ == "__main__": demo()
