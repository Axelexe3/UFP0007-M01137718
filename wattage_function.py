def wattage_Range(wat):
    if wat < 400: 
        return "Low power appliance"
    elif wat >= 400 and wat < 1000:
        return "Mid power appliance"
    else:
        return "High power appliance"

def price_cal(total,cost):
    return cost * (total/1000)

def hr_watts(list1,list2,list3):
    total = 0
    all_lists= list1 + list2 + list3
    for x in all_lists:
        total = total + x.wattage
    return (total/1000)*24
