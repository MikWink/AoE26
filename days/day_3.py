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
    
    result = 0
    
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
    
    return result