import random


class Sodoku:


    getsize = int(input("enter size "))


    def create_table (size: int ):
        table = [[_ for _ in range(size)] for _ in range(size)]
        return table

    def place_in (size: int):
        table = Sodoku.create_table(size)
        for i in range(size):
            for j in range(size):
                print(f"Current column: {[row[j] for row in table]}")
                value = random.randint(2, size)
                if value not in table[i] and value not in [row[j] for row in table]:
                    table[i][j] = value
                    
        return table


    
    
    


    def print_table(table):
        for row in table:
            print(row)

    

    

    

def main():
    x = Sodoku.create_table(Sodoku.getsize)
    Sodoku.print_table(x)
    y = Sodoku.place_in(Sodoku.getsize)
    Sodoku.print_table(y)


if __name__ == "__main__":
    main()