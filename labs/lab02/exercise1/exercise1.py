def time_to_minutes():
    time_parked = input("Enter time parked:")
    plate = input("Enter number plate")
    return time_parked, plate

def calculate_parking_fee(time_parked):
    if time_parked <= 15 :
        fee = 0
    elif time_parked <= 60 :
        fee = 3
    else :
        fee = ((time_perked-60)*2)+3
    if fee >= 20 :
        fee = 20
        return fee
def display_results(time_parked, plate,  parking_fee):
    print(f"time parked : {time_parked}")
    print(f"plate number : {plate}")
    print(f"parking fee : {parking_fee}")