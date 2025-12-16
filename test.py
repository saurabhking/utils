import csv

csv_file = open('test.txt', 'w') 
dat_file =  open('test.csv') 
csv_writer = csv.writer(csv_file)

for line in dat_file:
  csv_writer.writerow(line)