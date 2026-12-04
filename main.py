MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

profit = 0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def format_data(item, menu):
    item_water = item["water"]
    item_milk = item["milk"]
    item_coffee = item["coffee"]
    return (f"Water: {item_water}ml\n"
            f"Milk: {item_milk}ml\n"
            f"Coffee: {item_coffee}g\n"
            f"Money: ${profit:.2f}")

def calculate_total_cost(quarters, dimes, nickels, pennies, selection):
    values = {
        'quarter': 0.25,
        'dime': 0.10,
        'nickel': 0.05,
        'penny': 0.01
    }

    total_put_in_machine = (quarters * values['quarter'] +
             dimes * values['dime'] +
             nickels * values['nickel'] +
             pennies * values['penny'])

    coffee_cost = MENU[selection]["cost"]
    coffee_resource_selection = MENU[selection]["ingredients"]

    if total_put_in_machine < coffee_cost:
        print("Sorry, you don't have enough coins. Money refunded.")
        return

    for ingredient in coffee_resource_selection:
        if resources[ingredient] < coffee_resource_selection[ingredient]:
            print(f"Sorry, there is not enough {ingredient}.")
            return

    change = total_put_in_machine - coffee_cost

    global profit
    profit += coffee_cost

    for ingredient in coffee_resource_selection:
        resources[ingredient] -= coffee_resource_selection[ingredient]

    print(f"Here is ${change:.2f} in change.\nHere is your {selection}. Enjoy diva!")


machine_status = True
money = 0
quarters = 0
dimes = 0
nickels = 0
pennies = 0

# Prompt and collect user input
while machine_status:
    selection = input("What would you like? (espresso/latte/cappuccino): ").lower()
    if selection in ['espresso', 'latte', 'cappuccino']:
        print("Please insert coins.")
        quarters = int(input("how many quarters? "))
        dimes = int(input("how many dimes? "))
        nickels = int(input("how many nickels? "))
        pennies = int(input("how many pennies? "))

        calculate_total_cost(quarters, dimes, nickels, pennies, selection)

    elif selection == 'report':
        print(format_data(resources, MENU))

    elif selection == 'off':
        machine_status = False
        print("Machine is now off. See ya girl!")