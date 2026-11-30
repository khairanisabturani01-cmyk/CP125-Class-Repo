def calculate_delivery_cost(Charge, Weight):
    if Charge == "Domestic" :
        Rate = 5 * Weight
    elif Charge == "International" :
        Rate = 15 * Weight 
    else :
        Rate = 10
    return(Rate)

print(calculate_delivery_cost("Domestic", 10))
