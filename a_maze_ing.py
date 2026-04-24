from sys import argv, stderr


def a_maze_ing() -> int:
    if len(argv) != 2:
        stderr.write("Error: Usage python3 a-maze-ing.py <config.txt>")
        return 1
    print(f"{argv}")
    try:
        with open(argv[1]) as file:
            print(f"{file.read()}")
        maze = MazeGenerator()
        create_output_file(maze)
        open_maze_tui()
    except Exception as e:
        print(f"Error: {e}")
        return 2


if __name__ == "__main__":
    exit(a_maze_ing())
