from pathlib import Path 
INPUT = Path(__file__).parent/"inputs"/"day01.txt"

def solve_part1(text:str) -> int:
    count = {} #initialize hash table for tacking ids and counts
    # insert or update id count for each line of text
    for id_ in text:
        count[id_] = count.get(id_,0)+1

    # find the 3 most frequent ids
    most_3_freq = sorted(count, key=count.get, reverse=True)[:3]

    # mutiply the first 3 ids to get final answer
    total = int(most_3_freq[0])*int(most_3_freq[1])*int(most_3_freq[2])
    return total

def solve_part2(text:str) -> int:
    count = {} #initialize hash table for tacking ids and counts
    
    # insert or update id count for each line of text
    for id_ in text:
        count[id_] = count.get(id_,0)+1


    # find the 3 most frequent ids
    least_3_freq = sorted(count, key=count.get, reverse=False)[:3]

    # mutiply the first 3 ids to get final answer
    total = int(least_3_freq[0])*int(least_3_freq[1])*int(least_3_freq[2])
    return total
        

def main() -> None:
    text = INPUT.read_text().splitlines()
    #for row in text:
    #    print(row)

    print("Part 1: ",solve_part1(text))
    print("Part 2: ",solve_part2(text))
if __name__ == "__main__":
    main()
