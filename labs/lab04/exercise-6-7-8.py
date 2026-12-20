def find_overdraft_days(balance, transactions):
    overdraft_days = []

    for day, amount in enumerate(transactions):
        balance += amount
        if balance < 0:
            overdraft_days.append(day)

    return overdraft_days
print(find_overdraft_days(100, [-50, -80, -10, 200, -300])) 
print(find_overdraft_days(50, [20, -10]))                   
print(find_overdraft_days(0, [-1, 1, -1]))                   


def get_dry_spells(rainfall):
    dry_spells = []
    current_spell = 0

    for reading in rainfall:
        if reading == 0:
            current_spell += 1
        else:
            if current_spell > 0:
                dry_spells.append(current_spell)
                current_spell = 0

    if current_spell > 0:
        dry_spells.append(current_spell)

    return dry_spells


def find_longest_dry_spell(rainfall):
    dry_spells = get_dry_spells(rainfall)
    if not dry_spells:
        return 0
    return max(dry_spells)
print(get_dry_spells([0, 0, 5, 0, 0, 0, 2, 0]))          
print(find_longest_dry_spell([0, 0, 5, 0, 0, 0, 2, 0]))  

print(get_dry_spells([0, 4, 0, 0]))                      
print(find_longest_dry_spell([0, 4, 0, 0]))              

print(get_dry_spells([0, 0, 0]))                         
print(find_longest_dry_spell([0, 0, 0]))                 

print(get_dry_spells([1, 2]))                            
print(find_longest_dry_spell([1, 2]))                   

def find_personal_bests(times):
    if not times:
        return []

    best_time = times[0]
    personal_bests = [0]

    for i, time in enumerate(times[1:], start=1):
        if time < best_time:
            best_time = time
            personal_bests.append(i)

    return personal_bests
print(find_personal_bests([60, 50, 55, 52]))          
print(find_personal_bests([60, 58, 59, 55, 55, 57]))  
print(find_personal_bests([50, 52, 54]))              
print(find_personal_bests([]))                       