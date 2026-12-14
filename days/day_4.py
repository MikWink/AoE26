def part1(puzzle_input, debug=False):
    for line in puzzle_input:
        if line.count('?') == 0:
            substring = repeats(line)
            print(f"{line}: {len(substring)}")
        elif len(line) - 1 <= line.count('?') <= len(line):
            print(f"{line}: 1")
        elif len(line)-line.count('?') == 2:
            for el in range(len(line)):
                if line[el] != '?':
                    try:
                        if line[el+1] != '?':
                            print(f"{line}: 2")
                    except:
                        continue
                     
                        
    return 


def repeats(line):
    for i in range(1,len(line)):
        sub = line[:i]
        
        if sub * (len(line) // len(sub)) + (sub * (len(line) // len(sub)))[:len(line) - len(sub * (len(line) // len(sub)))] == line:
            return sub
    
    
def part2(puzzle_input, debug=False):
    
    return 