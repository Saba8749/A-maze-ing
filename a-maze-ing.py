from sys import argv, stderr


def a_maze_ing() -> str:
    if len(argv) != 2:
        stderr.write("Error: Usage python3 a-maze-ing.py <config.txt>")
        return 1
    print(f"{argv}")
    try:
        with open(argv[1]) as file:
            print(f"{file.read()}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    exit(a_maze_ing())
