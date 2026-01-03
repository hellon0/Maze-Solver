import pygame
import os
import sys
import random
import math

pygame.init()

WIDTH = 1280
HEIGHT = 720
BG_COLOR = 'black'
FPS = 60

BOTTOM = HEIGHT
TOP = 0
RIGHT = WIDTH
LEFT = 0

screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
runtime = 0

maze_width = 40
maze_height = 40

cell_size = (HEIGHT*0.8) / maze_height
mouse_size = cell_size+1
mouse_offset = (cell_size - mouse_size)/2
start_draw_pos = ((WIDTH/2) - (maze_width/2)*cell_size, (HEIGHT/2) - (maze_height/2)*cell_size)

goal_size = cell_size
goal_offset = (cell_size - goal_size)/2

trail = []

class Mouse:
    def __init__(self, position, size):
        self.position = position
        self.size = size

class Cell:
    def __init__(self, walls):
        #Boolean Tuple: (up, down, left, right)
        self.walls = walls
        self.visited = False
        self.isGoal = False
        

    def getUp(self):
        return self.walls[0]
    def getDown(self):
        return self.walls[1]
    def getLeft(self):
        return self.walls[2]
    def getRight(self):
        return self.walls[3]
    
    def setDirection(self, dir, new):
        self.walls[dir] = new


def init_blank_maze(w, h):
    maze = []
    row = []
    for i in range(h):
        for j in range(w):
            row.append(Cell((False, False, False, False)))
        maze.append(row)
        row = []
    
    maze[len(maze)-1][len(maze[len(maze)-1])-1].isGoal = True

    return maze

def build_maze(maze, x, y):


    while(True):
        maze[y][x].visited = True

        has_left = (x > 0 and not maze[y][x-1].visited)
        has_right = (x < len(maze[y]) - 1 and not maze[y][x+1].visited)
        has_up = (y > 0 and not maze[y-1][x].visited)
        has_down = (y < len(maze) - 1 and not maze[y+1][x].visited)
        has_unvisited_neighbor = has_left or has_right or has_up or has_down

        if (not has_unvisited_neighbor):
            break
        
        box = random.randint(1, 4)
        
        if (box == 1 and has_left):
            left_cell = maze[y][x-1]
            left_cell.walls = (left_cell.walls[0], 
                               left_cell.walls[1],
                               left_cell.walls[2],
                               True)
            
            maze[y][x].walls = (maze[y][x].walls[0],
                                maze[y][x].walls[1],
                                True,
                                maze[y][x].walls[3])
            
            build_maze(maze, x-1, y)
            continue
        elif (box == 1 and not has_left):
            box = random.randint(2, 4)
        if (box == 2 and has_right):
            right_cell = maze[y][x+1]
            right_cell.walls = (right_cell.walls[0], 
                               right_cell.walls[1],
                               True,
                               right_cell.walls[3])
            maze[y][x].walls = (maze[y][x].walls[0],
                                maze[y][x].walls[1],
                                maze[y][x].walls[2],
                                True)
            build_maze(maze, x+1, y)
            continue
        elif (box == 2 and not has_right):
            box = random.randint(3, 4)
        if (box == 3 and has_up):
            up_cell = maze[y-1][x]
            up_cell.walls = (up_cell.walls[0], 
                               True,
                               up_cell.walls[2],
                               up_cell.walls[3])
            maze[y][x].walls = (True,
                                maze[y][x].walls[1],
                                maze[y][x].walls[2],
                                maze[y][x].walls[3])
            build_maze(maze, x, y-1)
            continue
        if (has_down):
            down_cell = maze[y+1][x]
            down_cell.walls = (True, 
                               down_cell.walls[1],
                               down_cell.walls[2],
                               down_cell.walls[3])
            maze[y][x].walls = (maze[y][x].walls[0],
                                True,
                                maze[y][x].walls[2],
                                maze[y][x].walls[3])
            build_maze(maze, x, y+1)
            continue
    
    if (x == 0 and y == 0):
        for i in range (len(maze)):
            for j in range(len(maze[i])):
                maze[i][j].visited = False

    maze[maze_height-1][maze_width-1].walls = (maze[maze_height-1][maze_width-1].getUp(),
                                               maze[maze_height-1][maze_width-1].getDown(),
                                               maze[maze_height-1][maze_width-1].getLeft(),
                                               True)
        

            
def run_mouse(mouse, maze, goal_at):
    positions = []
    maze_map = []
    row = []
    for i in range(len(maze)):
        for j in range(len(maze[i])):
            row.append(abs(goal_at[0] - i) + abs(goal_at[1] - j))
        maze_map.append(row)
        row = []

    trail.append(mouse.position)
    
    

    while(mouse.position != goal_at):
        
        #left, right, up, down
        neighbors = []
        valid_neighbors = []

        if (mouse.position[0] > 0):
            neighbors.append(maze_map[mouse.position[1]][mouse.position[0]-1])
            valid_neighbors.append(neighbors[0])
        else:
            neighbors.append(None)
        if (mouse.position[0] < len(maze[mouse.position[1]])-1):
            neighbors.append(maze_map[mouse.position[1]][mouse.position[0]+1])
            valid_neighbors.append(neighbors[1])
        else:
            neighbors.append(None)
        if (mouse.position[1] > 0):
            neighbors.append(maze_map[mouse.position[1]-1][mouse.position[0]])
            valid_neighbors.append(neighbors[2])
        else:
            neighbors.append(None)
        if (mouse.position[1] < len(maze)-1):
            neighbors.append(maze_map[mouse.position[1]+1][mouse.position[0]])
            valid_neighbors.append(neighbors[3])
        else:
            neighbors.append(None)

        
        while True:
            maze[mouse.position[1]][mouse.position[0]].visited = True
            if (len(valid_neighbors) < 1):
                positions.pop()
                trail.pop()
                mouse.position = positions[len(positions)-1]
                break
            move = neighbors.index(min(valid_neighbors))
            

            if (move == 0 
                and maze[mouse.position[1]][mouse.position[0]].getLeft() 
                and not maze[mouse.position[1]][mouse.position[0]-1].visited):

                mouse.position = (mouse.position[0] - 1, mouse.position[1])
                positions.append(mouse.position)
                break
            elif (move == 0):
                valid_neighbors.remove(min(valid_neighbors))
                neighbors[move] = None
                continue

            if (move == 1 
                and maze[mouse.position[1]][mouse.position[0]].getRight() 
                and not maze[mouse.position[1]][mouse.position[0]+1].visited):

                mouse.position = (mouse.position[0] + 1, mouse.position[1])
                positions.append(mouse.position)
                break
            elif (move == 1):
                valid_neighbors.remove(min(valid_neighbors))
                neighbors[move] = None
                continue

            if (move == 2
                and maze[mouse.position[1]][mouse.position[0]].getUp() 
                and not maze[mouse.position[1]-1][mouse.position[0]].visited):

                mouse.position = (mouse.position[0], mouse.position[1] - 1)
                positions.append(mouse.position)
                break
            elif (move == 2):
                valid_neighbors.remove(min(valid_neighbors))
                neighbors[move] = None
                continue

            if (move == 3
                and maze[mouse.position[1]][mouse.position[0]].getDown() 
                and not maze[mouse.position[1]+1][mouse.position[0]].visited):

                mouse.position = (mouse.position[0], mouse.position[1] + 1)
                positions.append(mouse.position)
                break
            elif (move == 3):
                valid_neighbors.remove(min(valid_neighbors))
                neighbors[move] = None

        if(len(valid_neighbors) > 0):
            trail.append(mouse.position)
    
    
            
                
        
        
            
            


    

my_maze = init_blank_maze(maze_width, maze_height)
mouse = Mouse((0, 0), mouse_size)
mouse_rect = pygame.Rect(mouse.position[0], mouse.position[1], mouse.size, mouse.size)

build_maze(my_maze, 0, 0)
run_mouse(mouse, my_maze, (maze_height-1, maze_width-1))

Running = True
while(Running):
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            Running = False

    
    if runtime % 50 == 0:
        mouse.position = (0, 0)
        trail = []
        my_maze = init_blank_maze(maze_width, maze_height)
        build_maze(my_maze, 0, 0)
        run_mouse(mouse, my_maze, (maze_height-1, maze_width-1))
    

    screen.fill(BG_COLOR)

    current_draw_pos = start_draw_pos

    for i in range(maze_height):
        for j in range(maze_width):
            this_cell = my_maze[i][j]
            
            if this_cell.isGoal:
                goal = pygame.Rect(current_draw_pos[0], current_draw_pos[1], goal_size, goal_size)
                pygame.draw.rect(screen, 'blue', goal)

            if (j, i) == mouse.position:
                mouse_rect = pygame.Rect(current_draw_pos[0], current_draw_pos[1], mouse.size, mouse.size)
                pygame.draw.rect(screen, 'green', mouse_rect)

            for set in trail:
                if (j, i) == set:
                    mouse_rect = pygame.Rect(current_draw_pos[0], current_draw_pos[1], mouse.size, mouse.size)
                    pygame.draw.rect(screen, 'green', mouse_rect)


            if not this_cell.getUp():
                pygame.draw.line(screen, 'red', current_draw_pos, (current_draw_pos[0] + cell_size, current_draw_pos[1]), 3)
            if not this_cell.getDown():
                pygame.draw.line(screen, 'red', (current_draw_pos[0], current_draw_pos[1] + cell_size), (current_draw_pos[0] + cell_size, current_draw_pos[1] + cell_size), 3)
            if not this_cell.getLeft():
                pygame.draw.line(screen, 'red', current_draw_pos, (current_draw_pos[0], current_draw_pos[1] + cell_size), 3)
            if not this_cell.getRight():
                pygame.draw.line(screen, 'red', (current_draw_pos[0] + cell_size, current_draw_pos[1]), (current_draw_pos[0] + cell_size, current_draw_pos[1] + cell_size), 3)

            

            current_draw_pos = (current_draw_pos[0] + cell_size, current_draw_pos[1])
        
        current_draw_pos = (start_draw_pos[0], current_draw_pos[1] + cell_size)


    pygame.display.update()
    clock.tick(FPS)
    runtime += 1

pygame.quit()
