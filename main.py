from pathlib import Path
import sys

def write_entry(destination, text):
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode('utf-8'))

if __name__ == '__main__':
    text = 'I brought her a perfectly good dead mouse and she picked it up with the bag she uses for poo. In front of me.'
    destination = sys.argv[1] if len(sys.argv) > 1 else '/output/entry.txt'
    write_entry(destination, text)
