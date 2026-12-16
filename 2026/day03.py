from pathlib import Path
input_ = Path(__file__).parent/'inputs'/'day03.txt'


# approach 1: grid search w/ expanding window
# approach 2: dictionaries with rows or column embeddings?
# approach 3: projecting 2D matric into 1D space ?


def solve_problem1(text:str)->int:
    pad = 1
    valid_squares = 0
    # process text each line should be a row, index withing row represents column index
    l = len(text[0])
    print(l)
    r0,c0 = 0,0
    while (r0+pad) < l and (c0+pad) < l:
       while (c0+pad)<l:
          #check all elements in the two chosedn rows
          while (r0+pad)<l:
              print("--------------------")
              p1,p2 = text[r0][c0],     text[r0][c0+pad]
              p3,p4 = text[r0+pad][c0], text[r0+pad][c0+pad]
              print("[",(r0,c0), ",", (r0, c0+pad),"]") 
              print("[",(r0+pad,c0), ",", (r0+pad, c0+pad),"]")
              print("--------------------")
              print()
              if check_squares(p1,p2,p3,p4): valid_squares+=1
              r0+=1
          r0 = 0
          c0+=1
       pad+=1 #expand window size
       r0,c0 = 0,0

    # start with smallest square size 1
    # sequential search window across each row end column, check and increment for each valid square 
    # continue until window ends at (max_row, max_column)
    # increase window size by 1 repeat search for largeer window
    # continue increase and search procedure until window is set to size of grid
    # check and increment final square check
    # return total number of valid square contained within entire grid
    return valid_squares

def solve_problem2()->int:
    pass
def process_grid(text:str):
    pass
def search_grid():
    pass

def check_squares(p1:str,p2:str,p3:str,p4:str)->bool:
    '''check if current window represents valid square'''
    #print(p1+p2+p3+p4)
    if (p1+p2+p3+p4)=="####":
        return True
    return False
    

def main()->None:
    # process text file as grid
    text = input_.read_text().splitlines() # option 1 
    print(len(text[0]))
    #r_idx = 0
    #for r in text:
    #    print(r_idx, ": ", r)
    #    r_idx+=1
    print(solve_problem1(text))
    #solve_problem2()


if __name__ == "__main__":
    main()
