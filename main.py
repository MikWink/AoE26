from utils import get_puzzle_input
import days.day_1 
import days.day_2
import days.day_3
import days.day_4



def main():
    run_day(days.day_1, 1, False)
    run_day(days.day_2, 2, False)
    run_day(days.day_3, 3, False)
    run_day(days.day_4, 4, True)
    

def run_day(f, n, debug=False):
    print(f"========= DAY {n} =========\n")
    puzzle_input = get_puzzle_input(f"days/day_{n}_input.txt")
    print("PART 1:")
    print(f.part1(puzzle_input, debug))
    print("\nPART 2:")
    print(f.part2(puzzle_input, debug))
    print("")
    
    
if __name__ == "__main__":
    main()