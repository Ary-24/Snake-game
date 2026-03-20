import random

# Initial Setup
width = 10
height = 10
snake = [[5, 5], [5, 4], [5, 3]]  # List of [x, y] coordinates
head_y, head_x = snake[0]
food = [random.randint(0, height-1), random.randint(0, width-1)]

def generate_newfood(new_head, snake):
    while True:
        food = [random.randint(0, height-1), random.randint(0, width-1)]
        if food not in snake and food != new_head:
            return food
    
def get_move(head_y, head_x):
    move = input("Move (w/a/s/d): ").lower()

    if move == "w": head_y -= 1
    elif move == "s": head_y += 1
    elif move == "a": head_x -= 1
    elif move == "d": head_x += 1
    else:
        print("Invalid input, try again")
        return get_move(head_y, head_x)
    return [head_y, head_x]

while True:
    # 1. Draw the Grid
    for y in range(height):
        for x in range(width):
            if [y, x] == snake[0]:
                print("S", end=" ") # Head
            elif [y, x] in snake:
                print("s", end=" ") # Body
            elif [y, x] == food:
                print("F", end=" ") # Food
            else:
                print(".", end=" ") # Empty space
        print()
    
    #2. Get Input
    head_y, head_x = snake[0]
    new_head = get_move(head_y, head_x)

    if head_y < 0 or head_y >= height or head_x < 0 or head_x >= width:
        print("Game over!")
        break
    elif new_head in snake:
        print("Game over!")
        break
    else:
        snake.insert(0, new_head)

        if new_head == food:
            food = generate_newfood(new_head, snake)
        else:
            snake.pop()