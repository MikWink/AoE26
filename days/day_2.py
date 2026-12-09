def part1(puzzle_input, debug=False):
    
    if debug: print(puzzle_input)
    
    inst_map = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
    
    instructions = [inst_map[inst] for inst in puzzle_input[0]]
    if debug: print(instructions)
    
    
    waypoints = "123456"
    current_pos = 1
    result = 0
    
    for inst in instructions:
        res = (len(waypoints) - current_pos) + inst 
        if res > 6: res -= 6
        if debug: print(f"{current_pos}, {inst}, {res}")
        current_pos += res
        if current_pos > 6: current_pos -= 6
        result += res
        
    
    
    
    return result
    
def part2(puzzle_input, debug=False):
    
    return 