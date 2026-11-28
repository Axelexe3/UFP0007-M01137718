def wattage_Range(wat):
    if wat < 400: 
        return "Low power appliance"
    elif wat >= 400 and wat < 1000:
        return "Mid power appliance"
    else:
        return "High power appliance"



def menu():
    print("[1] Add appliance")
    print("[2] Show appliences")
    print("[3] Power consumption")
    print("[4] Exit")