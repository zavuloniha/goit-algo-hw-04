import argparse
from pathlib import Path
import shutil

def parse_argv():
    parser = argparse.ArgumentParser(description="Copy files to folder")
    parser.add_argument("--source", type=Path, required=True, help="Folder with files")
    parser.add_argument("--output", type=Path, default=Path("output"), help="Folder for copying")
    return parser.parse_args()
   

def recursive_copy(source: Path, output: Path ):
    try:
        for el in source.iterdir():
            if el.is_dir():
                recursive_copy(el, output)
            else:
                ext = el.suffix.lower().lstrip(".")
                if not ext:  
                    ext = "no_extension" 
                folder = output / ext
                folder.mkdir(exist_ok=True, parents=True)
                shutil.copy(el, folder)
    except Exception as e:
        print(f"Error on copy files: {e}")

def main():
    args = parse_argv()
    print(args.source, args.output)
    args.output.mkdir(parents=True, exist_ok=True)
    recursive_copy(args.source, args.output)

if __name__ == "__main__":
    main()
