"""One reply that ends a group-chat argument, draft.

25 words or fewer. The trick: make everyone steelman the other side
before replying, which nobody actually wants to do. Draft below.
"""

# "please" makes it sound reasonable, which is exactly why it works:
# nobody can refuse without looking like the problem.
LINE = (
    "Before anyone replies, please summarize the other person's "
    "argument to their satisfaction. I'll wait."
)


def main() -> None:
    assert len(LINE) <= 280 and len(LINE.split()) <= 25
    try:
        import os
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
