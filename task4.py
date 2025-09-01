def robot_simulator(x, y, direction, instructions):
    
    directions = ["N", "E", "S", "W"]
    
    moves = {
        "N": (0, 1),
        "E": (1, 0),
        "S": (0, -1),
        "W": (-1, 0)
    }
    dir_index = directions.index(direction)

    for cmd in instructions:
        if cmd == "R":  # Turn right
            dir_index = (dir_index + 1) % 4
        elif cmd == "L":  # Turn left
            dir_index = (dir_index - 1) % 4
        elif cmd == "A":  # Advance forward
            dx, dy = moves[directions[dir_index]]
            x += dx
            y += dy

    final_direction = directions[dir_index]
    return x, y, final_direction
print("Enter starting X coordinate:")
x = int(input())
print("Enter starting Y coordinate:")
y = int(input())
print("Enter starting direction (N, E, S, W):")
direction = input().upper()
print("Enter instructions (R, L, A):")
instructions = input().upper()

final_x, final_y, final_dir = robot_simulator(x, y, direction, instructions)

print(f"\nFinal Position: {{ {final_x}, {final_y} }}")
print(f"Final Direction: {final_dir}")

    
