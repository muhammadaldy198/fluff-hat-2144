import os
import shutil


def main() -> None:
    # The cartoon is the entry: a smug retriever in exploded fluff.
    here = os.path.dirname(os.path.abspath(__file__))
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.png")
    os.makedirs(os.path.dirname(output) or ".", exist_ok=True)
    source = os.path.join(here, "cartoon.jpg")
    if os.path.getsize(source) > 1_048_576:
        raise ValueError("cartoon must be at most 1 MiB")
    shutil.copyfile(source, output)


if __name__ == "__main__":
    main()
