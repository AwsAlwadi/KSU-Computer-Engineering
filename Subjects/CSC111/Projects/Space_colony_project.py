WATER_PER_PERSON = 3.5
def get_pop_density(colony):
    return colony['population'] / colony['area']


def get_water_days(colony):
     return int(colony["water"] / (colony["population"] * WATER_PER_PERSON))

def transfer_water(colony, other, amount):
    if amount > colony["water"]:
        return False
    colony["water"] -= amount
    other["water"] += amount
    return True

def display(colony):
    print('Colony' + colony['name'])
    print('Population :'+ str(colony['population']))
    print('Area :' + str(colony['area']), 'Population Density:' + str(get_pop_density(colony)))
    print('Water :' + (colony['water']) + ' liters, can last for' + str(get_pop_density(colony)) + 'days')

#------------main program------------
c1 = {'name':'X1','population': 150,"area":3000.0,"water":450000.0}

name = input('Enter colony c2 name:  ')
population = int(input('Enter colony c2 population:  '))
if population < 0:
    population = 0
area = int(input('Enter colony c2 area  :'))
if area < 0:
    area = 1.0
water = float(input('Enter colony c2 water supply:  '))
if water < 0:
    water = 0.0
c2 = {'name':name,'population': population,"area":area,"water":water}
choice = 0
while choice != 5:
    print('-' * 32)
    print("1.  Display colony 1 information")
    print("2.  Display colony 2 information")
    print("3.  Transfer water from colony 1 to colony 2")
    print("4.  Transfer water from colony 2 to colony 1")
    print("5.  Exit")
    choice = int(input('=> '))
    if choice == 1:
        display(c1)
    elif choice == 2:
        display(c2)
    elif choice == 3:
        amount = float(input('How much should be transferred:  '))
        if transfer_water(c1, c2, amount):
            print('Transfer completed')
        else:
            print('Transfer failed')
    elif choice == 4:
        amount = float(input('How much should be transferred:  '))
        if transfer_water(c2, c1, amount):
            print('Transfer completed')
        else:
            print('Transfer failed')
    elif choice == 5:
        print('Goodbye')
    else:
        print('ERROR: Incorrect input')
