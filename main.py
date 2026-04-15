import argparse
import json
from pathlib import Path

from arxiv_to_prompt import process_latex_source


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--path",
        help="Path to split, for example: G:/My Drive/prompt/ACM-CAIS-2026-speculative/rebuttal.json",
    )
    return parser.parse_args()

def handle_text(item) -> str:
    assert item["type"] == "text"

    return item["data"]

def handle_file(item) -> str:
    assert item["type"] == "file"

    filepath = base_path / "asset" / item["data"]
    with open(filepath, "r") as f:
        return f.read()

def handle_latex_folder(item) -> str:
    assert item["type"] == "latex_folder"

    folderpath = base_path / item["data"]
    latex_source = process_latex_source(local_folder=folderpath)
    
    assert latex_source

    return latex_source


def main() -> None:
    with open(path, "r") as f:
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
        result_list.append(v)
    
    result = "\n".join(result_list)
    print(result)


if __name__ == "__main__":
    args = parse_args()
    path = Path(args.path)
    base_path = path.parent

    main()
