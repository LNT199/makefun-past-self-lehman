import os

# One line to my past self before buying Lehman on Friday, September 12, 2008.
ENTRY = (
    "Past me, Friday, Sep 12, 2008: don't buy Lehman at $3.65 trusting "
    "Bear's $10 rescue—Sep 15 brings Chapter 11 and $0.21, Sep 16 hands "
    "AIG $85B. Too big to fail takes one weekend off—yours."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)

if __name__ == "__main__":
    main()
