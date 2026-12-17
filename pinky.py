import sys

if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('Usage: python3 pinky.py <name of the file>')
    filename = sys.argv[1]

    with open(filename) as file:
        src = file.read()
        print(src)