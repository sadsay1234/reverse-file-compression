# Reverse File Compression

Because some files just aren\'t insecurely massive enough.

`Reverse File Compression` is a tiny desktop app that lets you:
- Pick any file
- Detect its current size
- Inflate it to a target size you choose

It works by copying the original file and padding the copy with extra zero bytes until it reaches the target size.

## Joke Disclaimer
This is the opposite of compression. It\'s like buying a vacuum-sealed pillow and then shipping it with bricks.

## Requirements
- Python 3.10+
- Tkinter (usually included with standard Python installs)

## Run
```bash
python reverse_file_compression.py
```

## How To Use
1. Choose an input file.
2. Choose where to save the inflated output file.
3. Enter a target size in MB.
4. Click **Inflate File**.

## Notes
- The target size must be larger than the original size.
- Original file is not modified.
