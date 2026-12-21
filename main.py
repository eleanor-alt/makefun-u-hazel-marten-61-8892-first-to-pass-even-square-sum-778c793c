import os
import sys

# Inputs hold at most 1,000-digit integers and the answer at most ~2,006
# digits, well inside Python's default conversion limit; raise it anyway so
# exact big-integer parsing can never trip the guard.
sys.set_int_max_str_digits(100000)


def solve(data):
    if data.startswith(b"\xef\xbb\xbf"):
        data = data[3:]
    total = 0
    _int = int
    for token in data.split():
        # The last byte is the final decimal digit; '0' is 48, so the byte's
        # own parity is the digit's parity, and the digit's parity is the
        # integer's. Odd integers are skipped without ever parsing them.
        if not token[-1] & 1:
            x = _int(token)
            total += x * x
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

    names = sorted(n for n in os.listdir(in_dir) if n.endswith(".in"))
    if not names:
        names = sorted(os.listdir(in_dir))

    os.makedirs(out_dir, exist_ok=True)
    for name in names:
        case_id = name[:-3] if name.endswith(".in") else name
        with open(os.path.join(in_dir, name), "rb") as f:
            total = solve(f.read())
        with open(os.path.join(out_dir, case_id + ".out"), "wb") as f:
            f.write(str(total).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
