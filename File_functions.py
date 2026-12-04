def save(list,filename):
    import csv
    with open(filename,"w", newline="",encoding="utf-8") as f:
        writer = csv.writer(f)
        for t in list:
            writer.writerow(t.to_row())

import csv
import os

def load(filename, cls):
    items = []
    if not os.path.exists(filename):
        return items
    with open(filename, "r", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if row:
                name = row[0]
                wattage = int(row[1])
                items.append(cls(name, wattage))
    return items

def save_total(filename,total):
    with open(filename,"w", newline="",encoding="utf-8") as f:
        f.write(str(total))

def load_total(filename):
     with open(filename, "r",encoding="utf-8") as f:
          content = f.read().strip()
          if not content:
               return 0.0
          return float(content)

def search(low_list, mid_list, high_list):
    query = input("Search applience  name:").strip().lower()
    found = False

    for x in low_list:
        if query in x.name.lower():
            print(f"Found: {x.name}")
            found = True

    for x in mid_list:
            if query in x.name.lower():
                print(f"Found: {x.name}")
                found = True

    for x in high_list:
            if query in x.name.lower():
                print(f"Found: {x.name}")
                found = True

    if not found:
         print("No matching appliences found")
