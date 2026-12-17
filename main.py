import os


def solve_maze(rows):
    c = len(rows[0])
    w = c + 2
    wall = b"#" * w
    grid = bytearray(wall + b"".join(b"#" + r + b"#" for r in rows) + wall)
    s = grid.find(83)  # 'S'
    e = grid.find(69)  # 'E'
    grid[s] = 1
    grid[e] = 2
    # One shared distance array: each cell is claimed by exactly one side,
    # and the grid mark (1 or 2) says which, so the stored depth is exact.
    dist = [0] * len(grid)
    front_s = [s]
    front_e = [e]
    depth_s = 0
    depth_e = 0
    best = -1
    while front_s and front_e:
        if best >= 0 and depth_s + depth_e + 1 >= best:
            return best
        if len(front_s) <= len(front_e):
            nd = depth_s + 1
            nxt = []
            append = nxt.append
            for cell in front_s:
                nb = cell - w
                v = grid[nb]
                if v == 46:  # '.'
                    grid[nb] = 1
                    dist[nb] = nd
                    append(nb)
                elif v == 2:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + w
                v = grid[nb]
                if v == 46:
                    grid[nb] = 1
                    dist[nb] = nd
                    append(nb)
                elif v == 2:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell - 1
                v = grid[nb]
                if v == 46:
                    grid[nb] = 1
                    dist[nb] = nd
                    append(nb)
                elif v == 2:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + 1
                v = grid[nb]
                if v == 46:
                    grid[nb] = 1
                    dist[nb] = nd
                    append(nb)
                elif v == 2:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
            front_s = nxt
            depth_s = nd
        else:
            nd = depth_e + 1
            nxt = []
            append = nxt.append
            for cell in front_e:
                nb = cell - w
                v = grid[nb]
                if v == 46:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif v == 1:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + w
                v = grid[nb]
                if v == 46:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif v == 1:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell - 1
                v = grid[nb]
                if v == 46:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif v == 1:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + 1
                v = grid[nb]
                if v == 46:
                    grid[nb] = 2
                    dist[nb] = nd
                    append(nb)
                elif v == 1:
                    cand = nd + dist[nb]
                    if best < 0 or cand < best:
                        best = cand
            front_e = nxt
            depth_e = nd
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        rows = block.split(b"\n")
        answers.append(str(solve_maze(rows)))
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, name.rsplit(".", 1)[0] + ".out")
    with open(out_path, "w") as f:
        f.write("\n".join(answers) + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
