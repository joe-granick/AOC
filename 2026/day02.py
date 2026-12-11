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


def main()->None:
    text = INPUT.read_text().strip() 
    print(text)
    print("Part 1: ", solve_part1(text))

if __name__ == "__main__":
    main()
