def wattage_Range(wat):
    if wat < 400: 
        return "Low power appliance"
    elif wat >= 400 and wat < 1000:
        return "Mid power appliance"
    else:
        return "High power appliance"

def total_power(pwr):
     total = total + pwr

def menu():
    print("[1] Add appliance")
    print("[2] Show appliences")
    print("[3] Power consumption")
    print("[4] Exit")

class Appliences:
    def __init__(self, name, wattage):
        self.name = name
        self.wattage = wattage
    def consumption(self):
         x = float(input("How long has it been on in hours"))
         pwr = self.wattage * x
         total_power(pwr)
         return pwr

class High_power_appliences(Appliences):
    def __init__(self, name, wattage):
        super().__init__(name, wattage)
        
class Low_power_appliences(Appliences):
    def __init__(self, name, wattage):
        super().__init__(name, wattage)

class Mid_power_appliences(Appliences):
    def __init__(self, name, wattage):
        super().__init__(name, wattage)



high_power_appliences={}
mid_power_appliences={}
low_power_appliences={}

names=[]

menu()
options = int(input("Choose an options: "))

while options != 0:
    if options == 1:
        wat = int(input("Enter applience wattage"))
        if wattage_Range(wat) == "Low power appliance":
            names[0] = str(input("Enter applience name"))
            names[0] = Low_power_appliences(names[0],wat)
            low_power_appliences.add(names[0])
        elif wattage_Range(wat) == "Mid power appliance":
            names[0] = str(input("Enter applience name"))
            names[0] = Mid_power_appliences(names[0],wat)
            mid_power_appliences.add(names[0])
        elif wattage_Range(wat) == "High power appliance":
            names[0] = str(input("Enter applience name"))
            names[0] = High_power_appliences(names[0],wat)
            high_power_appliences.add(names[0])
        else: print("Invalid wattage")
    elif options == 2:
        for x in low_power_appliences:
            print(x)
        for x in mid_power_appliences:
                    print(x)
        for x in high_power_appliences:
                    print(x)
        


    



