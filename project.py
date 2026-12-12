import random
from argparse import ArgumentParser
import json
            
class Customer():
    """
    Created by Nevan Vando
    Creates a person that has a name and preferred shoe type
    """
    
    def __init__(self, name, type): 
        self.name = name
        self.type = type
        self.budget = random.randint(50, 100)
    def __str__(self):
        """
        Created by: Nevan Vando
        Skill: Magic method other than __init__
        
        Properly formats the print() function for customer objects
        """
        
        return f"{self.name} likes {self.type}"
        
class Store:

    def __init__(self, employees=5, difficulty="normal"):
        self.cleanliness = 100
        self.money = 2500
        self.employees = employees
        self.ads_customer = 0
        self.inventory = {
            "boots": {"backroom": 5, "shelf": 0, "capacity": 8},
            "casual": {"backroom": 5, "shelf": 0, "capacity": 12},
            "formal": {"backroom": 5, "shelf": 0, "capacity": 6},
            "sports": {"backroom": 5, "shelf": 0, "capacity": 10}}
        multiplier = {
            "easy": 3, "normal": 2.2, "hard": 1.5}[difficulty]

        self.prices = {
            shoe: cost * multiplier
            for shoe, cost in costs.items()}

        self.reputation = 50

def generate_customers(store=None, cust1=3, cust2=4):
    """
    Created by Nevan Vando
    Skill: Conditional Expression
    
    Generates a random number of customer objects

    Args:
        store(Store) - A store object

    Returns:
        list: A list of Customer objects, in other words todays customers

    Side Effects:
        Creates a random number of customer objects
    """
    
    num_customers = random.randint(cust1, cust2)
    if store is not None:
        num_customers += store.ads_customer

    for i in range(num_customers):
        random_type = random.randint(1, 4)
        cust_type = ("Formal" if random_type == 1 else "Casual" if 
                     random_type == 2 else "Sport" if 
                     random_type == 3 else "Boots")

        todays_cust.append(Customer(f"Customer {i + 1}", cust_type))

    return todays_cust

def buy_stock(store):
    """Let the player buy shoes for the backroom until they enter 'done'.

    Each purchase reduces the money available for the next one.

    Args:
        store (Store): The store object containing its money and inventory
       

    Returns:
        None.

    Side effects:
        Deducts the cost of each purchase from the store's money and adds
        the purchased shoes to the backroom.
    """

    while True:
        print(f"\nMoney left: ${store.money}"
              f"\n---------------------")
        shoe_type = input("\nformal - $45 \ncasual - $40 \nsports - $55 \n"
                          "boots - $35 \nType done to finish the day: ")

        if shoe_type == "done" :
            break

        quantity = int(input("How many pairs? "))
        total_cost = costs[shoe_type] * quantity

        if store.money >= total_cost:
            store.money -= total_cost
            store.inventory[shoe_type]["backroom"] += quantity
            break
        else:
            print("You don't have enough money for that purchase.")
            
            break
    
def maintain_store(inventory, cleaning_mins, cleanliness):
    """ Restock the shelves, clean the store, and figure out customer satisfaction.
 
    Args:
        inventory (dict): Each shoe type maps to a dict with "backroom",
            "shelf", and "capacity" (all ints).
            Example: {"boots": {"backroom": 10, "shelf": 2, "capacity": 8}}
        cleaning_mins (int): Minutes spent cleaning the store.
        cleanliness (int): Cleanliness score before cleaning (0 to 100).
 
    Returns:
        dict: The new "cleanliness" score, the "satisfaction" score,
            and the number of "pairs_stocked".
 
    Side effects:
        Moves shoes from the backroom to the shelf in the inventory.
        """
    pairs_stocked = 0

    for shoe in inventory:
        room_left = inventory[shoe]["capacity"] - inventory [shoe]["shelf"]
        in_backroom = inventory[shoe]["backroom"]

        if in_backroom < room_left:
            amount = in_backroom
        else:
            amount = room_left
        inventory[shoe]["shelf"] = inventory[shoe]["shelf"] + amount
        inventory[shoe]["backroom"] = inventory[shoe]["backroom"] - amount
        pairs_stocked = pairs_stocked + amount

    cleanliness = cleanliness + cleaning_mins * 2
    if cleanliness > 100:
        cleanliness = 100

    full_shelves = 0
    for shoe in inventory:
        if inventory[shoe]["shelf"] == inventory[shoe]["capacity"]:
            full_shelves = full_shelves + 1
    satisfaction = cleanliness // 2 + full_shelves * 10
    if satisfaction > 100:
        satisfaction = 100
    return {
        "cleanliness": cleanliness,
        "satisfaction": satisfaction,
        "pairs_stocked": pairs_stocked,
    }

def big_decisions(store, hire, hire_cost, ad_cost, emp_needed):
    """
    Decide whether to hire employee(s) and/or pay for an advertising post to
    attract more customers.
    
    Args:
        store (dict): stores the amounbt of money a store has, the number of
        employees, and number of customers
        hire (int): provides the number of employees the plaayer wants to hire,
        which could be zero
        hire_cost (int): the cost of hiring an employee
        ad_cost (int): the ost of posting an advertisement
        emp_needed (int): the number of employees needed to keep the 
        store running.

    Returns:
        None
    Side Effects:
        Reduces the store’s available money when an action is taken. 
        May increase the employee count and expected customer numbers.
    """

    for emp in range(hire):
        if store.money < hire_cost:
            print(f"You hired {emp+1} employee(s). You need more money to hire "
                  "another employee.")
            break
        else:
            store.money -= hire_cost
            store.employees += 1
    
    print(f"Money remaining: ${store.money}\nEmployees: "
          f"{store.employees}\nCustomers: {store.ads_customer}")
    
    ad_choice = input(f"You can post an ad for ${ad_cost}. Would you like to?"
                      "(yes/no)")
    if ad_choice == "yes":
        if store.money < ad_cost:
            print(f"You need an additional ${ad_cost - store.money} to post "
                  f"an advertisement.")
        else:
            store.money -= ad_cost
            additional_customers = random.randint(2, 3)
            store.ads_customer += additional_customers
            print("Your advertisement post attracted more customers.")
    
    if store.employees < emp_needed:
        print("Your store could still use more employees.")
        
    print(f"Money remaining: ${store.money}\nEmployees: "
          f"{store.employees}\nCustomers: {store.ads_customer}")
    
def sales_summary(total_sold):
    """
    Author: Lusenie Turay

    Techniques : dictionary comprehension, list comprehension.

    Args:
        total_sold (dict): Shoe type to total pairs sold during the game.

    Returns:
        tuple: (best, worst), each a list of shoe types.
            - Nothing sold: ([], []).
            - Only one shoe type sold, or every shoe sold the same amount:
              worst is [].
            - Tied for best: every tied shoe is in best.

    Side effects:
        None.

    """
    sold = {shoe: count for shoe, count in total_sold.items() if count > 0}
    if not sold:
        return [], []

    most = max(sold.values())
    least = min(sold.values())

    best = [shoe for shoe in sold if sold[shoe] == most]
    worst = [] if most == least else [shoe for shoe in sold if sold[shoe] == least]
    return best, worst
    
def employee_wages(store, wage=40):
    """ Pay every employee at the end of the day.
    
    Args:
        store (Store): the store the employees belong to
        wage (int): the amount paid to each employee
        
    Returns:
        bool: returns true if all mployees wee paid, false otherwise
        
    Side effects: 
        Deducts payroll from the store money attribute and prints
        a summary.
    """
    if wage < 0:
        raise ValueError("The wage must be a positive number")

    if store.money < wage * store.employees:
        can_continue = handle_unpaid_wages(store, wage)

        if can_continue == False:
            return False

    total_deduction = wage * store.employees
    store.money -= total_deduction

    print(f"Payroll: ${total_deduction}\nMoney remaining: ${store.money}")
    return True

def handle_unpaid_wages(store, wage=40):
    """Calculate the minimum layoffs and let the player fire or go bankrupt.

    Args:
        store (Store): The store with its money and employee count.
        wage (int): Payment per employee.

    Returns:
        bool: False for bankruptcy, True when payroll becomes affordable.

    Side effects:
        Prints the payroll shortage and minimum employees to fire.
        May reduce store.employees based on the player's choices.
    """
    while store.money < wage * store.employees:
        employees_to_fire = 0

        while store.money < wage * (store.employees - employees_to_fire):
            employees_to_fire += 1

        print(f"You need ${wage * store.employees - store.money:.2f} "
              "more for payroll.")
        print(f"You must fire at least {employees_to_fire} employee(s) "
              "to afford payroll.")

        choice = input("Enter 'fire' or 'bankrupt': ").strip().lower()

        if choice == "bankrupt":
            print("You filed for bankruptcy. Game over.")
            return False
        elif choice == "fire" and store.employees > 0:
            store.employees -= 1
            print(f"Employees remaining: {store.employees}")

    return True

def sell_shoes(store, shoe_type, difficulty):
    """
    Created by Nevan Vando
    Skill: f strings containing expressions
    
    Updates the selling value of each shoe based on the difficulty selected
    in parse_args
    
    Args: 
        store(Store) - The main store object the user is playing on
        
    Returns:
        earnings(int) - The amount of money made for that current transaction
    """
    
    if store.inventory[shoe_type]["backroom"] > 0:
        store.inventory[shoe_type]["backroom"] -= 1
        
        if difficulty == "hard":
            store.money += (costs[shoe_type]) * 1.5
            print(f"\nYou made ${int(costs[shoe_type] * 1.5)}. ")
            earnings = (costs[shoe_type]) * 1.5
        elif difficulty == "normal":
            store.money += costs[shoe_type] * 2.2
            print(f"\nYou made ${int(costs[shoe_type] * 2)}. ")
            earnings = (costs[shoe_type]) * 2.2
        else:
            store.money += costs[shoe_type] * 3
            print(f"\nYou made ${int(costs[shoe_type] * 3)}. ")
            earnings = (costs[shoe_type]) * 3
        
        store.cleanliness -= 15
        print(f"\n{todays_cust[0]} and bought {shoe_type} shoes.")
        todays_cust.pop(0)
        return earnings
    return 0
    
def print_summary(total_sold, won):
    """
    Author: Lusenie Turay
    
    Techniques: Sequence Unpacking
    
    This is a display helper. The sales logic
    is in sales_summary, which claims the techniques.

    Techniques claimed: dictionary comprehension, list comprehension.


    Args:
        total_sold (dict): Shoe type to total pairs sold during the game.
        won (bool): True if the player finished with money, False if bankrupt.

    Returns:
        None.

    Side effects:
        Prints the ending message.
    """
    best, worst = sales_summary(total_sold)

    if not best:
        print("No shoes sold this game.")
        return

    if won:
        print("You retired!")
    else:
        print("Game over.")
    print(f"Best seller: {' and '.join(best)}")
    if worst:
        print(f"Worst seller: {' and '.join(worst)}")
                
def sell_to_customers(store, customers, served_per_employee=2, mess_per_customer=3):
    """Let customers still in the store at the end of the day shop on
    their own.

    Staff can help employees * served_per_employee customers, highest
    budget first; the rest walk out. Each customer buys their preferred
    type if it's in stock. Otherwise, with a chance equal to store
    cleanliness, they buy the in-stock type priced closest to the one
    they wanted.

    Args:
        store (Store): The store making the sales.
        customers (list of Customer): Customers who are still in the store.
        served_per_employee (int): Customers each employee can help.
        mess_per_customer (int): Cleanliness lost per customer served.

    Returns:
        tuple: (sold, revenue, walkouts) - pairs sold per type (dict),
            money earned (float), and customers who left (int).

    Side effects:
        Updates stock, store.money, and store.cleanliness; prints sales.
    """
    type_to_key = {"Formal": "formal", "Casual": "casual",
                   "Sport": "sports", "Boots": "boots"}
    inventory = store.inventory
    sold = {key: 0 for key in inventory}
    revenue = 0

    def in_stock(key):
        return inventory[key]["shelf"] + inventory[key]["backroom"] > 0

    capacity = store.employees * served_per_employee
    queue = sorted(customers, key=lambda cust: cust.budget, reverse=True)
    served = queue[:capacity]
    walkouts = len(queue) - len(served)
    if walkouts:
        print(f"{walkouts} customer(s) left because no one was free to "
              "help them.")

    for customer in served:
        wanted = type_to_key[customer.type]
        choice = None

        if in_stock(wanted):
            choice = wanted
        elif random.randint(1, 100) <= store.cleanliness:
            substitutes = [key for key in inventory if in_stock(key)]
            if substitutes:
                choice = min(substitutes, key=lambda key: abs(
                    store.prices[key] - store.prices[wanted]))

        if choice is None:
            walkouts += 1
            print(f"{customer.name} left without buying.")
            continue

        spot = "shelf" if inventory[choice]["shelf"] > 0 else "backroom"
        inventory[choice][spot] -= 1
        sold[choice] += 1
        revenue += store.prices[choice]
        note = "" if choice == wanted else f" instead of {wanted}"
        print(f"{customer.name} bought {choice}{note} for "
              f"${store.prices[choice]:.2f}.")

    store.money += revenue
    store.cleanliness = max(0, store.cleanliness
                            - mess_per_customer * len(served))
    return sold, revenue, walkouts
                                  

def save_day_report(store, day, sold, revenue, filename="store_history.json"):
    
    
    
    """Save today's results to a JSON history file and return game totals.

    Day 1 starts a new history.

    Args:
        store (Store): The store at the end of the day.
        day (int): Current day number.
        sold (dict): Pairs sold per type today.
        revenue (int): Money earned today.
        filename (str): Path of the history file.

    Returns:
        dict: total_sold, total_revenue, days_played, and money_change.

    Side effects:
        Reads and rewrites the history file.
    """
    history = []

    if day > 1:
        try:
            with open(filename, "r", encoding="utf-8") as file:
                history = json.load(file)
        except (FileNotFoundError, json.JSONDecodeError):
            history = []

    history.append({
        "day": day,
        "money": store.money,
        "revenue": revenue,
        "sold": sold,
        "employees": store.employees,
        "cleanliness": store.cleanliness,
    })

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)

    total_sold = {
        key: sum(record["sold"].get(key, 0) for record in history)
        for key in sold
    }

    previous_money = history[-2]["money"] if len(history) > 1 else 2500

    return {
        "total_sold": total_sold,
        "total_revenue": sum(record["revenue"] for record in history),
        "days_played": len(history),
        "money_change": store.money - previous_money,
    }
def parse_args(arglist):
    """ Parse command-line arguments.
    
    Expect three mandatory arguments:
        - store_name: the name that the user chooses for the store
        - shoe_pref: the user's prefered shoe store
        - difficulty: level of difficulty (Normal - Starts them off with 10 
        shoes, easy starts them with 20 shoes, hard starts them with 5 shoes)
        
    Args:
        arglist (list of str): command-line arguments.
        
    Returns:
        namespace: parsed arguments as a namespace.
    """
    parser = ArgumentParser()
    parser.add_argument("store_name", help="name of the shoe store")
    parser.add_argument("shoe_pref", help="preferred shoe store")
    parser.add_argument("difficulty", type= str.lower, 
                        choices=["easy", "normal", "hard"], 
                        help="game level of difficulty")
    return parser.parse_args(arglist)

def main():
    args = parse_args(None)

    day = 0
    employees = int(input("How many employees would you like to start with? "))
    store = Store(employees, args.difficulty)
    total_sold = {shoe: 0 for shoe in store.inventory}
    bankrupt = False

    print(f"\n--- Welcome to {args.store_name}! ---")
    print(f"A {args.shoe_pref} shoe store!")
    print(f"Difficulty: {args.difficulty}")

    while store.money > (store.employees * 40):
        day += 1
        actions = 3
        daily_sold = {shoe: 0 for shoe in store.inventory}
        daily_revenue = 0

        print(f"\nDay: {day}")

        todays_cust.clear()
        generate_customers(store)
                
        while actions > 0:
            for customer in todays_cust:
                print(customer)
            choice = input(
                "\nWould you like to buy stock, sell shoes, or clean?"
                "\n-------------------------------------------------"
                f"\nYou have {actions} actions left: "
                "\nType done to finish the day: "
            )
            
            if choice == "done":
                break

            elif choice == "buy":
                buy_stock(store)
                actions -= 1

            elif choice == "sell":
                shoe_type = input("\nWhat shoe would you like to sell? ")
                revenue = sell_shoes(store, shoe_type, args.difficulty)
                actions -= 1
                if revenue > 0:
                    daily_sold[shoe_type] += 1
                    daily_revenue += revenue
                
            elif choice == "clean":
                actions -= 1
                cleaning_mins = int(input("\nHow many minutes will you clean? "))
                
                result = maintain_store(
                store.inventory, cleaning_mins, store.cleanliness)
                
                store.cleanliness = result["cleanliness"]
                
                print("\nStore maintenance results:")
                print(f"{result} \n")
        sold, revenue, walkouts = sell_to_customers(store, todays_cust)
        for shoe in sold:
            daily_sold[shoe] += sold[shoe]
        daily_revenue += revenue
        todays_cust.clear()

        print("\nCurrent inventory:")

        for shoe, stock in store.inventory.items():
            print(f"{shoe}: {stock}")

        hire = int(
            input("\nHow many additional employees would you like to hire? ")
        )

        big_decisions(store, hire, 400, 300, 5)

        for shoe in daily_sold:
            total_sold[shoe] += daily_sold[shoe]

        paid = employee_wages(store)

        if paid == False:
            bankrupt=True
            break

        save_choice = input("\nWould you like to save today's report?: ")

        if save_choice == "yes":
            report = save_day_report(store, day, daily_sold, daily_revenue)
            print("Report saved successfully.")

        print("\n--- End of day ---")
        print(f"Money: ${store.money}")
        print(f"Employees: {store.employees}")
        
    print_summary(total_sold, won=not bankrupt)


if __name__ == "__main__":
    costs = {"formal": 45, "casual": 40, "sports": 55, "boots": 35}
    todays_cust = []
    main()
