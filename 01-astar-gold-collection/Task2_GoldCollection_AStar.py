import random
import heapq
import time



GRID_SIZE = 10  # 10x10 grid
EMPTY = '.'
OBSTACLE = 'X'
GOLD = '*'
HOME = 'H'

environment = [[EMPTY for _ in range(GRID_SIZE)] for _ in range(GRID_SIZE)]

home = (GRID_SIZE // 2, GRID_SIZE // 2)
environment[home[0]][home[1]] = HOME

def print_grid():
    for row in environment:
        print(' '.join(row))
    print()

print_grid()

NUM_GOLD = 5
NUM_OBSTACLES = 10

def place_items(symbol, count):
    placed = 0
    while placed < count:
        x = random.randint(0, GRID_SIZE - 1)
        y = random.randint(0, GRID_SIZE - 1)
        
        if environment[x][y] == EMPTY:
            environment[x][y] = symbol
            placed += 1

place_items(GOLD, NUM_GOLD)
place_items(OBSTACLE, NUM_OBSTACLES)

print("Environment with gold and obstacles:")
print_grid()


def heuristic(a, b):
    """Manhattan distance (horizontal + vertical distance)."""
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def get_neighbors(pos):
    """Return valid neighboring cells (up, down, left, right)."""
    x, y = pos
    neighbors = []
    for dx, dy in [(-1,0), (1,0), (0,-1), (0,1)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < GRID_SIZE and 0 <= ny < GRID_SIZE:
            if environment[nx][ny] != OBSTACLE:
                neighbors.append((nx, ny))
    return neighbors

def a_star(start, goal):
    """Find shortest path from start to goal using A*."""
    open_set = []
    heapq.heappush(open_set, (0, start))
    came_from = {}
    g_score = {start: 0}
    
    while open_set:
        _, current = heapq.heappop(open_set)
        if current == goal:
            break
        
        for neighbor in get_neighbors(current):
            temp_g = g_score[current] + 1
            if neighbor not in g_score or temp_g < g_score[neighbor]:
                g_score[neighbor] = temp_g
                f_score = temp_g + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score, neighbor))
                came_from[neighbor] = current
    
    
    path = []
    node = goal
    while node in came_from:
        path.append(node)
        node = came_from[node]
    path.reverse()
    return path
print("Testing A* from Home to first gold:")

gold_positions = [(i, j) for i in range(GRID_SIZE) for j in range(GRID_SIZE) if environment[i][j] == GOLD]
if gold_positions:
    path = a_star(home, gold_positions[0])
    print("Path found:", path)
    print("Path length:", len(path))
else:
    print("No gold found!")
print("Testing A* from Home to first reachable gold:")
gold_positions = [(i, j) for i in range(GRID_SIZE) for j in range(GRID_SIZE) if environment[i][j] == GOLD]

found_path = False
for gold in gold_positions:
    path = a_star(home, gold)
    if path:  
        print(f"Found path to gold at {gold}:")
        print("Path:", path)
        print("Path length:", len(path))
        found_path = True
        break

if not found_path:
    print("No reachable gold found ")





def move_robot_along_path(path):
    """Move step-by-step along the path."""
    for (x, y) in path:
        
        environment[x][y] = 'R'   
        print_grid()
        time.sleep(0.2)           
        environment[x][y] = EMPTY 

def collect_all_gold():
    gold_positions = [(i, j) for i in range(GRID_SIZE) for j in range(GRID_SIZE) if environment[i][j] == GOLD]
    robot_pos = home
    collected = 0

    while gold_positions:
        
        paths = [(a_star(robot_pos, g), g) for g in gold_positions if a_star(robot_pos, g)]
        if not paths:
            print("No reachable gold left.")
            break
        path_to_gold, target = min(paths, key=lambda x: len(x[0]))

        print(f"Moving to gold at {target} ...")
        move_robot_along_path(path_to_gold)
        robot_pos = target

        
        environment[target[0]][target[1]] = EMPTY
        collected += 1
        print(f"Collected gold #{collected}!\n")

       
        path_home = a_star(robot_pos, home)
        print("Returning to Home...")
        move_robot_along_path(path_home)
        robot_pos = home

        
        gold_positions = [(i, j) for i in range(GRID_SIZE) for j in range(GRID_SIZE) if environment[i][j] == GOLD]

    print(f"✅ All gold collected! Total: {collected}")


collect_all_gold()
