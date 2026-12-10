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
    
    if debug: print(puzzle_input)
        
    inst_map = {'r': 1, 'o': 2, 'y': 3, 'g': 4, 'b': 5, 'v': 6}
    
    instructions = [inst_map[inst] for inst in puzzle_input[0]]
    if debug: print(instructions)
    
    waypoints = "123456"
    current_pos = 1
    result = 0
    max_step = 6
    
    while len(instructions) > 0:
        
        step = (current_pos + max_step)
        if step > 6: step -= 6
        if step in instructions:
            distance = (len(waypoints)-current_pos)+step
            if distance > 6 : distance -= 6
            instructions.remove(step)
            if debug: print(f"current position: {current_pos}\nlargest step to: {step}\ndistance: {distance}\nnext position: {step}\n")
            current_pos = step
            result += distance
            max_step = 6
        else:
            max_step -= 1
            
        
        
    
    return result