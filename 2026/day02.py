from pathlib import Path
INPUT = Path(__file__).parent/"inputs"/"day02.txt"


# solve distance needed to travel to waypoints in roygby

def solve_part1(text:str)->int:
    ROYGBV = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}    
    current = "r"
    distance = 0
    
    for waypoint in text:
        
        add_distance = 0
        c_val, w_val = ROYGBV[current], ROYGBV[waypoint]
        
        if c_val >= w_val:
            add_distance = 6 - abs(c_val-w_val)
        else:
            add_distance = abs(c_val-w_val)
        
        current = waypoint
        distance += add_distance

    return distance

def solve_part2(text:str)->int:
    color = "roygbv"
    total_dist = 0
    input_freq = {}
    for letter in text: input_freq[letter] = input_freq.get(letter,0)+1
    current_letter = next_letter = "r"
    for _ in range(len(text)):
        #print("i: ", _)
        while input_freq.get(next_letter,0)==0:
            print("find next")
            # find next waypoint in index with furthest distance
            next_letter_index = (color.index(next_letter)-1)%6
            next_letter = color[next_letter_index]
            print("current: ", current_letter, ", next: ",next_letter)
            if next_letter==current_letter: break 
        total_dist += find_distance(current_letter,next_letter)
        print("current: ", current_letter, ", next: ",next_letter)
        print("distance: ", total_dist)
        input_freq[next_letter]-=1
        current_letter = next_letter
    

    return total_dist

def find_distance(current_letter:str, next_letter:str)->int:
    color = "roygbv"
    return (color.index(next_letter) - color.index(current_letter))%len(color) or len(color)
 
def main()->None:
    text = INPUT.read_text().strip() 
    print("Part 1: ", solve_part1(text))
    print("Part 2: ", solve_part2(text))

if __name__ == "__main__":
    main()
