import csv
print("Parsing the Names from the CSV: ")
html=''
names=[]
with open('people-100.csv','r') as file:
    csv_Reader=csv.reader(file)
    next(csv_Reader)
    for line in csv_Reader:
        # print(line[2],end="  ")  #first name
        # print(line[3])  #last name
        names.append(f"{line[2]} {line[3]}")

    
for name in names:
    print(name)   
html+=f"<p> There are Currently {len(names)} public conntributors, Thank You!"

html+= '\n<ul>'
for name in names:
    html+=f'\n\t<li>{name}<\\li>'
html+='<\\ul>'    
print(html)