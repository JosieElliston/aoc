with open("2020/day18/lines.txt", "r") as f:
    lines = f.readlines()

def step(tokens: list[str|int]) -> list[str|int]:
    if "(" in tokens:
        assert ")" in tokens
        raise NotImplemented
    a = tokens[0]
    assert isinstance(a, int)
    opp = tokens[1]
    assert isinstance(opp, str)
    b = tokens[2]
    assert isinstance(b, int)
    
    c = {
        "+": lambda a, b: a + b,
        "*": lambda a, b: a * b,
    }[opp](a, b)

    return [c] + tokens[3:]

def solve(tokens: list[str|int]) -> int:
    # print("solve", tokens)
    if "(" in tokens:
        assert tokens.count("(") == tokens.count(")")
        start_i = 0
        while tokens[start_i] != "(":
            start_i += 1
        
        depth = 1
        end_i = start_i + 1
        while depth != 0:
            token = tokens[end_i]
            if token == "(":
                depth += 1
            elif token == ")":
                depth -= 1
            end_i += 1
        end_i -= 1
        assert tokens[end_i] == ")"
        assert tokens[start_i] == "("
        return solve(tokens[:start_i] + [solve(tokens[start_i+1: end_i])] + tokens[end_i+1:])

    while len(tokens) != 1:
        tokens = step(tokens)
    assert isinstance(tokens[0], int)
    return tokens[0]

total = 0
for line in lines:
    tokens: list[str|int] = []
    for token in line:
        if token == " ":
            continue
        if token == "\n":
            continue
        if token.isdigit():
            tokens.append(int(token))
        else:
            tokens.append(token)

    total += solve(tokens)


print(total)