import argparse, json

def transpose(m):
    return [list(row) for row in zip(*m)]

def mat_add(a, b):
    return [[a[i][j] + b[i][j] for j in range(len(a[0]))] for i in range(len(a))]

def mat_mul(a, b):
    bt = transpose(b)
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]

def main():
    p = argparse.ArgumentParser(description="Matrix operations on JSON arrays.")
    p.add_argument("op", choices=["transpose", "add", "mul"])
    p.add_argument("a", help="Matrix A as JSON")
    p.add_argument("b", nargs="?", help="Matrix B as JSON")
    args = p.parse_args()
    a = json.loads(args.a)
    if args.op == "transpose":
        res = transpose(a)
    elif args.op == "add":
        res = mat_add(a, json.loads(args.b))
    else:
        res = mat_mul(a, json.loads(args.b))
    print(json.dumps(res))

if __name__ == "__main__":
    main()
