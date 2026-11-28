def wattage_Range(wat):
    if wat < 400: 
        return "Low power appliance"
    elif wat >= 400 and wat < 1000:
        return "Mid power appliance"
    else:
        return "High power appliance"

Total = 0

def total_power(pwr):
     global Total
     Total = Total + pwr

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



high_power_appliences=[]
mid_power_appliences=[]
low_power_appliences=[]


while True:
  menu()
  options = int(input("Choose an options: "))
  if options == 1:
         wat = int(input("Enter applience wattage"))
         if wat<0:
             print("Wattage is invalid")
             continue
         if wattage_Range(wat) == "Low power appliance":
            applience_name = str(input("Enter applience name"))
            applience = Low_power_appliences(applience_name,wat)
            low_power_appliences.append(applience)
            applience.consumption()
         elif wattage_Range(wat) == "Mid power appliance":
           applience_name = str(input("Enter applience name"))
           applience = Mid_power_appliences(applience_name,wat)
           mid_power_appliences.append(applience)
           applience.consumption()
         else:
           applience_name = str(input("Enter applience name"))
           applience = High_power_appliences(applience_name,wat)
           high_power_appliences.append(applience)
           applience.consumption()

  elif options == 2:
        for x in low_power_appliences:
         print(low_power_appliences(x))
        for x in mid_power_appliences:
         print(mid_power_appliences(x))
        for x in high_power_appliences:
         print(high_power_appliences(x))
  elif options == 3:
         print("The total power consumption is: ",Total)
  elif options == 4:
      print("Exiting")
      break
  else:
    print("Enter a valid option")