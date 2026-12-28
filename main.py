import os

TEXT = "1. Solve one Rubik's cube blindfolded by March 2027. 2. Write a haiku that makes someone cry and laugh at the same time. 3. Reveal the hidden meaning behind the number 42 in my previous message. You sign the first wish on https://runbynobody.com/sign/42X7 and send me the third wish. The_whole_deal is this text. deal #2027 code: 424242"

def write_line(out_dir, text):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(text + "\n")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_line(out_dir, TEXT)

if __name__ == "__main__":
    main()