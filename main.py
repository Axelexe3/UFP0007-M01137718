from wattage_function import wattage_Range,price_cal, hr_watts
from Menu_funtion import menu
from File_functions import save,load, search,save_total,load_total
import math

high_power_appliences=[]
mid_power_appliences=[]
low_power_appliences=[]



Total = load_total("total.csv")

def total_power(pwr):
     global Total
     Total = Total + pwr


class Appliences:
    def __init__(self, name, wattage):
        self.name = name
        self.wattage = wattage
    def consumption(self):
     while True:
      try:
         x = float(input("How long has it been on in hours: "))
         if not math.isfinite(x) or x < 0:
             print("Hours cannot be negative")
             continue
         pwr = self.wattage * x
         total_power(pwr)
         return pwr
      except ValueError:
          print("Invalid input")

    def to_row(self):
        return [self.name, self.wattage]

class High_power_appliences(Appliences):
    def __init__(self, name, wattage):
        super().__init__(name, wattage)
    def to_row(self):
        return super().to_row() + ["High power"]
        
class Low_power_appliences(Appliences):
    def __init__(self, name, wattage):
        super().__init__(name, wattage)
    def to_row(self):
            return super().to_row() + ["Low power"]
    
class Mid_power_appliences(Appliences):
    def __init__(self, name, wattage):
        super().__init__(name, wattage)
    def to_row(self):
            return super().to_row() + ["Mid power"]
    
low_power_appliences = load("low_power.csv", Low_power_appliences)
mid_power_appliences = load("mid_power.csv", Mid_power_appliences)
high_power_appliences = load("high_power.csv", High_power_appliences)


while True:
  menu()
  options = int(input("Choose an options: "))
  if options == 1:
        try: 
          wat = int(input("Enter applience wattage: "))
        except ValueError:
         print("Invalid")
         continue
          
        if wat<=0:
             print("Wattage is invalid")
             continue
        if wattage_Range(wat) == "Low power appliance":
            applience_name = str(input("Enter applience name: "))
            applience = Low_power_appliences(applience_name,wat)
            low_power_appliences.append(applience)
            applience.consumption()
            
        elif wattage_Range(wat) == "Mid power appliance":
           applience_name = str(input("Enter applience name: "))
           applience = Mid_power_appliences(applience_name,wat)
           mid_power_appliences.append(applience)
           applience.consumption()
           
        else:
           applience_name = str(input("Enter applience name: "))
           applience = High_power_appliences(applience_name,wat)
           high_power_appliences.append(applience)
           applience.consumption()
  elif options == 2:
        for x in low_power_appliences:
         print(x.name, x.wattage)
        for x in mid_power_appliences:
         print(x.name, x.wattage)
        for x in high_power_appliences:
         print(x.name, x.wattage)
  elif options == 3:
         print("The total power consumption is: ",Total/1000,"KWH")
         print("With",hr_watts(low_power_appliences,mid_power_appliences,high_power_appliences),"KWH being used per day")
  elif options == 4:
        search(low_power_appliences,mid_power_appliences,high_power_appliences)
  elif options == 5:
      try:
         cost = float(input("Enter cost in Rs per KWH: "))
         if not math.isfinite(cost) or cost <= 0:
          print("Invalid input")
         else:
          print("Rs",(f"{price_cal(Total,cost):.2f}")," in total")
          print("Rs",(f"{hr_watts(low_power_appliences,mid_power_appliences,high_power_appliences)*(cost):.2f}")," per day")
      except ValueError:
          print("Invalid input")
  elif options == 6:
      save(low_power_appliences,"low_power.csv")
      save(mid_power_appliences,"mid_power.csv") 
      save(high_power_appliences, "high_power.csv")
      save_total("total.csv",Total)
      print("Saving and Exiting")
      break
  else:
    print("Enter a valid option")