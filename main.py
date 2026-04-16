import argparse
import json
from pathlib import Path
import re
from typing import List

from arxiv_to_prompt import process_latex_source


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--path",
        help="Path to split, for example: G:/My Drive/prompt/ACM-CAIS-2026-speculative/rebuttal.json",
    )
    return parser.parse_args()


def handle_text(item) -> List[str]:
    assert item["type"] == "text"

    return [item["data"]]


def handle_file(item) -> List[str]:
    assert item["type"] == "file"

    filepath = base_path / "asset" / item["data"]
    # print(f"Reading file: {filepath}")
    with open(filepath, "r", encoding="utf-8") as f:
        data = f.read()

    return [f"Here is {item['desc']}.", data]


def merge_blank_lines(text: str) -> str:
    return re.sub(r"\n{3,}", "\n\n", text)


def handle_latex_folder(item) -> List[str]:
    assert item["type"] == "latex_folder"

    folderpath = base_path / item["data"]
    data = process_latex_source(local_folder=folderpath, keep_comments=False)

    assert data

    data = merge_blank_lines(data)

    return [f"Here is {item['desc']}.", data]


def main() -> None:
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    result_list = []

    for item in data:
        match item["type"]:
            case "text":
                v = handle_text(item)
            case "file":
                v = handle_file(item)
            case "latex_folder":
                v = handle_latex_folder(item)
            case _:
                raise NotImplementedError(f"Unsupported type: {item['type']}")
        result_list.append("\n".join(v))

    result = "\n\n".join(result_list)

    with open(Path("workdir") / "result.txt", "w", encoding="utf-8") as f:
        f.write(result)


if __name__ == "__main__":
    args = parse_args()
    path = Path(args.path)
    base_path = path.parent

    main()
