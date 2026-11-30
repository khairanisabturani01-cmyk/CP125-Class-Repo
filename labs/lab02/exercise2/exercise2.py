def order():
    item_price = input("Enter item price:")
    quantity = input("Enter order quantity:")
    distance_km = input("Enter the distance in km:")
    return item_price, quantity, distance_km

def order_discount(item_price):
    if item_price >= 200 :
        discount = (item_price*0.15)+item_price
    elif item_price >= 100 :
        discount = (item_price*0.1)+item_price    
    elif item_price >= 50 :
        discount = (item_price*0.05)+item_price   
    else: 
        discount = item_price 
    if item_price >= 80 :
        delivery_fee = 0  
    elif < 80 : and distance_km <= 5 :
        delivery_fee = 5
    else : 
        delivery_fee = 5 + ((distance_km-5)+1.5)
    return discount, delivery_fee
def display_results(time_parked, plate,  parking_fee):
    print(f"time parked : {time_parked}")
    print(f"plate number : {plate}")
    print(f"parking fee : {parking_fee}")
