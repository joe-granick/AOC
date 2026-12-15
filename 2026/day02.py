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
/*
def solve_part2(text:str)->int:
    total_distance = 0
    # construct table of waypoint instructions remaining for each color
    input_freq = {"r":0, "o":0,"y":0,"g":0,"b":0, "v":0}
    input_set = set()
    for wp in text: 
        input_freq[wp] = input_freq.get(wp,0)+1
        input_set.add(wp)
    
    # arrrange waypoints for max distance coverage
 
    
    letter = "r" # set initial waypoint letter if starting at r
        
    # if letter remains in input traverse 6 spaces for each, then 0 out and find next
    depth = 0

    while input_set: 
        if input_freq[letter]>0:
            depth = 0
            total_distance += (6*input_freq[letter])
            input_freq[letter] = 0 
            input_set.remove(letter)
        else:
            while letter not in input_set:
                depth+=1
                letter = next_furthest(letter,depth)
            
            total_distance += (6-depth)
            input_freq[letter]-=1
            depth = 0 
    return total_distance 

*/
def solve_part2(text:str)->int:
    color = "roygbv"
    total_dist = 0
    input_freq = {}
    for letter in text: input_freq[letter] = input_freq.get(letter,0)
    current_letter = next_letter = "r"
    # for i in range(len(text)):

    while input_freq[next_letter]==0:
        # find next waypoint in index with furthest distance
        next_letter_index = color.index(next_letter)
        next_letter = color.index[next_letter_index]
    total_dist += find_distance(current_letter,next_letter)
    input_freq[next_letter]-=1
    current_letter = next_letter
    

    return total_dist

def find_distance(current_letter, next_letter)
    color = "roygbv"
    return (color.index(next_letter) - color.index(current_letter))%len(color) or len(color)
 
#def find_next(

/*
def next_furthest(current_waypoint:str, current_depth:int)->str:
    #if there are no more of the current waypoints, find the next furthest letter available
    ROYGBV = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5} 
    roygbv_index = "roygbv"
    i = ROYGBV[current_waypoint]
    return roygbv_index[(i - current_depth)%len(roygbv_index)]

*/

def main()->None:
    text = INPUT.read_text().strip() 
    print("Part 1: ", solve_part1(text))
    print("Part 2: ", solve_part2(text))

if __name__ == "__main__":
    main()
