import csv

INPUT_FILE = "orders.csv"
OUTPUT_FILE = "invalid_orders.csv"
ls = []









def main():
    with open(INPUT_FILE, 'r') as myFile:
        myReader = csv.reader(myFile)
        next(myReader)
        ls = list(myReader)
        
    with open(OUTPUT_FILE, 'w') as newFile:
        myWriter = csv.writer(newFile)
        for myItem in ls:
            myWriter.writerow(myItem)


if __name__ == "__main__":
    main()