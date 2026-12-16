from pathlib import Path
input_ = Path(__file__).parent/'inputs'/'day03.txt'


# approach 1: grid search w/ expanding window
# approach 2: dictionaries with rows or column embeddings?
# approach 3: projecting 2D matric into 1D space ?


def solve_problem1(text:str)->int:
    
    # process text each line should be a row, index withing row represents column index
    # start with smallest square size 1
    # sequential search window across each row end column, check and increment for each valid square 
    # continue until window ends at (max_row, max_column)
    # increase window size by 1 repeat search for largeer window
    # continue increase and search procedure until window is set to size of grid
    # check and increment final square check
    # return total number of valid square contained within entire grid
    pass

def solve_problem2()->int:
    pass
def process_grid(text:str):
    pass
def search_grid():
    pass
def check_squares:
    pass

def main()->None:
    text = input_.read_text().strip() 
    print(text)
    solve_problem1()
    solve_problem2()


if __name__ == "__main__":
    main()
