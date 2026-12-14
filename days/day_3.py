def part1(puzzle_input, debug=False):
    result = 0
    grid = []
    for line in puzzle_input:
        row = []
        for symbol in line:
            if symbol == ".":
                row.append(0)
            else:
                row.append(1)
        grid.append(row)
                
                
    if debug: [print(row) for row in grid]
    
    for y,row in enumerate(grid):
        for x,element in enumerate(row):
            if element == 1:
                result += check_for_square(x, y, grid, debug)
            

    return result

def check_for_square(x, y, grid, debug):
    if x == len(grid[0]) - 1:
        return 0
    if y == len(grid) - 1:
        return 0

    count = 0
    
    for i in range(x+1,len(grid[y])):
        dob_y = y + (i-x)
        if debug: print(f"Checking coordinates: {x},{y}\nright: {i},{y}\ndiagonal: {i},{dob_y}\ndown: {x},{dob_y}")
        if grid[y][i] == 1:
            if debug: print(f"len of grid {len(grid)} and y +(i-x) = {dob_y}")
            if len(grid)<= dob_y: 
                if debug: print(i)
                if debug: print("Skipped because not enough room for square!\n")
                continue
            if grid[dob_y][x] == 1 and grid[dob_y][i] == 1:
                if debug: print("Square found!")
                if debug: print(i)
                if debug: [print(row) for row in grid]
                count += 1
        if debug: print()
    
    return count

    
def part2(puzzle_input, debug=False):
    result = 0
    
    grid = []
    for line in puzzle_input:
        row = []
        for symbol in line:
            if symbol == ".":
                row.append(0)
            else:
                row.append(1)
        grid.append(row)
                
                
    if debug: [print(row) for row in grid]
    if debug: print()
    
    for i in range(len(grid)):
        for k in range(len(grid[0])):
            if grid[i][k] == 1:
                result += check_diagonal(k, i, grid, debug)
                
    
    return result


def check_diagonal(x1, y1, grid, debug):
    count = 0
    for y2 in range(len(grid)):
        for x2 in range(len(grid[0])):
            if x2 > x1 and y2 >= y1:
                
                if grid[y2][x2] != 1:
                    continue
                
                a = x2 - x1 
                b = y2 - y1
                
                x3 = x2 - b
                y3 = y2 + a
                
                x4 = x3 - a
                y4 = y3 - b
                
                if (x3 < 0 or x4 < 0 or y3 < 0 or y4 < 0) or (x3 >= len(grid[0]) or x4 >= len(grid[0]) or y3 >= len(grid) or y4 >= len(grid)):
                    continue
                
                if debug: print(f"({x1},{y1})\t({x2},{y2})\n{grid[y1][x1]}\t{grid[y2][x2]}\n({x4},{y4})\t({x3},{y3})\n{grid[y4][x4]}\t{grid[y3][x3]}\n")
                if grid[y1][x1] == 1 and grid[y2][x2] == 1 and grid[y3][x3] == 1 and grid[y4][x4] == 1:
                    if debug: print("Count ++")
                    count +=1
                
                
            
    if debug: [print(row) for row in grid]
    if debug: print(f"Count: {count}")
    
    return count