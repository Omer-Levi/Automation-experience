import csv

ls = []
with open('orders.csv', 'r') as myFile:
    myReader = csv.reader(myFile)
    next(myReader)
    ls = list(myReader)
    
