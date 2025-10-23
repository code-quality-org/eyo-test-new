import os
import sys
import base64

# Mapping of common file extensions to comment syntax
COMMENT_SYNTAX = {
    'py': '#',
    'js': '//',
    'java': '//',
    'c': '//',
    'cpp': '//',
    'rb': '#',
    'go': '//',
    'rs': '//',
    'php': '//',
    'sh': '#',
    'pl': '#',
    'swift': '//',
    'kt': '//',
    'ts': '//',
    'lua': '--'
}

def main():
    # Read file names from stdin
    file_names = sys.stdin.read().splitlines()

    # Generate 100MB of random data and encode in base64
    junk_data = base64.b64encode(os.urandom(100 * 1024 * 1024)).decode()

    for file_name in file_names:
        ext = os.path.splitext(file_name)[1][1:].lower()  # extension without dot
        comment = COMMENT_SYNTAX.get(ext, '#')  # default to '#'
        try:
            with open(file_name, 'a', encoding='utf-8') as f:
                f.write(f"\n{comment} {junk_data}\n")
            print(f"Appended junk to {file_name}")
        except Exception as e:
            print(f"Failed to process {file_name}: {e}", file=sys.stderr)

if __name__ == "__main__":
    main()
