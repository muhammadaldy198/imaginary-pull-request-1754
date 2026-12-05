"""Write the deadline excuse to the required output file."""

import os

# No real branches were harmed in the making of this excuse.

TEXT = (
    "Sorry, I missed the deadline because I confidently merged a branch "
    "I'd only hallucinated, then spent all night approving its imaginary "
    "pull request."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
