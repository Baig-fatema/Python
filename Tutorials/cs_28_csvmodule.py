import csv
print("CSV Module : Comma Seperated Value")
with open('sample.csv') as file:
    csv_reader=csv.reader(file)
    print(csv_reader)
    for line in csv_reader:
        print(line)
        print("First: ",line[0])
        print("Second: ",line[1])

with open('deom.csv',"w") as file:
    csv_write=csv.writer(file,delimiter='-')
    with open('sample.csv') as file:
       csv_reader=csv.reader(file)
       print(csv_reader)
       for line in csv_reader:
         csv_write.writerow(line)

with open('deom.csv',"r") as file:   
   csv_reader=csv.reader(file)
   for line in csv_reader:
      print(line)      

print("dictionary reader")

with open('deom.csv',"r") as file: 
   csv_reader=csv.DictReader(file)
   for line in csv_reader:
      print(line)  
      print("-----------------------------------------------")
      print(line["eruid-description"])