#Stacks of cash.py - This program will utilize a function that must be called
def main(): 

    def dollar_rows (): 
        rows = "$"
#Input for number of dollar signs
rows = input("Please type the number of rows to print: ")
#function for dollar signs
for r in rows: 
    rows += 1
    print(rows)

    #end of function

if __name__=='__main__':
    main()