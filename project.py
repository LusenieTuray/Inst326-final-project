import random
from argparse import ArgumentParser
from market_rules import (PRICE_HIGH_RATIO, PRICE_LOW_RATIO, HIGH_PRICE_DROP, 
LOW_PRICE_BOOST, GOOD_REPUTATION, BAD_REPUTATION, GOOD_REPUTATION_BOOST, BAD_REPUTATION_DROP,COMPETITOR_PRICES, BASE_DEMAND, STARTING_PRICES, STARTING_REPUTATION)

class Shoe:
    
    def __init__(self, name, type = ""):
        self.type = type
        self.name = name
        if type == "Formal":
            self.price = 80
        elif type == "Casual":
            self.price = 70
        elif type == "Sport":
            self.price = 90
        elif type == "Boots":
            self.price = 60
        else:
            self.price = 50
            
class Customer():
    
    def __init__(self, name, type): 
        self.name = name
        self.type = type
        self.budget = random.randint(50, 100)
    def __repr__(self):
        return f"{self.name} likes {self.type}"
        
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
    
        total_sold = {key: sum(record["sold"].get(key, 0) for record in history)
                      for key in sold}
        previous_money = history[-2]["money"] if len(history) > 1 else 2500
        return {
            "total_sold": total_sold,
            "total_revenue": sum(record["revenue"] for record in history),
            "days_played": len(history),
            "money_change": store.money - previous_money,
        }
def sell_to_customers(store, customers, served_per_employee=3, mess_per_customer=3):
        """Sell shelf stock to today's customers.

    Staff can help employees * served_per_employee customers, richest
    first; the rest walk out. Each customer buys their preferred type if
    it's in stock and affordable. Otherwise, with a chance equal to store
    cleanliness, they buy the affordable in-stock type closest to their
    budget.

    Args:
        store (Store): The store making the sales.
        customers (list of Customer): Today's customers.
        served_per_employee (int): Customers each employee can help.
        mess_per_customer (int): Cleanliness lost per customer served.

    Returns:
        tuple: (sold, revenue, walkouts) - pairs sold per type (dict),
            money earned (int), and customers who left (int).

    Side effects:
        Updates shelf stock, store.money, and store.cleanliness; prints sales.
    """

    prices = {key: Shoe("", cust_type).price
              for cust_type, key in TYPE_TO_KEY.items()}
    inventory = store.inventory
    sold = {key: 0 for key in inventory}
    revenue = 0

    capacity = store.employees * served_per_employee
    queue = sorted(customers, key=lambda cust: cust.budget, reverse=True)
    served = queue[:capacity]
    walkouts = len(queue) - len(served)
    if walkouts:
        print(f"{walkouts} customer(s) left because no one was free to "
              "help them.")

    for customer in served:
        wanted = TYPE_TO_KEY[customer.type]
        choice = None

        if (inventory[wanted]["shelf"] > 0
                and prices[wanted] <= customer.budget):
            choice = wanted
        elif random.randint(1, 100) <= store.cleanliness:
            substitutes = [key for key in inventory
                           if key != wanted
                           and inventory[key]["shelf"] > 0
                           and prices[key] <= customer.budget]
            if substitutes:
                choice = min(substitutes,
                             key=lambda key: customer.budget - prices[key])

        if choice is None:
            walkouts += 1
            print(f"{customer.name} (budget ${customer.budget}) left "
                  "without buying.")
            continue

        inventory[choice]["shelf"] -= 1
        sold[choice] += 1
        revenue += prices[choice]
        note = "" if choice == wanted else f" instead of {wanted}"
        print(f"{customer.name} bought {choice}{note} for ${prices[choice]}.")

    store.money += revenue
    store.cleanliness = max(0, store.cleanliness
                            - mess_per_customer * len(served))
    return sold, revenue, walkouts
class Store:

    def __init__(self, employees=5):
        self.cleanliness = 100
        self.money = 2500
        self.employees = employees
        self.ads_customer = 0
        self.prices = dict(STARTING_PRICES)
        self.reputation = STARTING_REPUTATION
        self.inventory = {
            "boots": {"backroom": 5, "shelf": 0, "capacity": 8},
            "casual": {"backroom": 5, "shelf": 0, "capacity": 12},
            "formal": {"backroom": 5, "shelf": 0, "capacity": 6},
            "sports": {"backroom": 5, "shelf": 0, "capacity": 10}
        }

        

def generate_customers(store=None, cust1=2, cust2=4):
    """
    Generates a random number of customer objects

    Args:
        store(Store) - A store object

    Returns:
        list: A list of Customer objects, in other words todays customers

    Side Effects:
        Creates a random number of customer objects
    """
    
    todays_cust = []
    num_customers = random.randint(cust1, cust2)
    if store is not None:
        num_customers += store.ads_customer

    for i in range(num_customers):
        random_type = random.randint(1, 4)
        if random_type == 1:
            cust_type = "Formal"
        elif random_type == 2:
            cust_type = "Casual"
        elif random_type == 3:
            cust_type = "Sport"
        else:
            cust_type = "Boots"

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
    costs = {"formal": 45, "casual": 40, "sports": 55, "boots": 35}

    while True:
        print(f"Money left: ${store.money}")
        shoe_type = input("\n Would you like to buy shoes? Or sell?\n"
                          "\n ---------------------------------------"
                          "\nformal - $45 \ncasual - $40 \nsports - $55 \n"
                          "boots - $35 \nType done to finish the day. ")

        if shoe_type == "done":
            break

        quantity = int(input("How many pairs? "))
        total_cost = costs[shoe_type] * quantity

        if store.money >= total_cost:
            store.money -= total_cost
            store.inventory[shoe_type]["backroom"] += quantity
        else:
            print("You don't have enough money for that purchase.")
    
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
    


def calculate_market_demand(store_prices, competitor_prices, base_demand, reputation):
    """
    Args:
        store_prices (dict): Shoe type to our price.
        competitor_prices (dict): Shoe type to the competitor's price. Same keys.
        base_demand (dict): Shoe type to starting demand (whole number). Same keys.
        reputation (int): Store reputation from 0 to 100.
        
    Returns:
        dict: Shoe type to today's demand, as a whole number.

    Raises:
        ValueError: If reputation is not between 0 and 100.

    Side effects:
        None.
    """
    if not 0 <= reputation <= 100:
        raise ValueError("Reputaion must be between 0 and 100. ")

    # Reputation changes demand for every shoe
    if reputation >= GOOD_REPUTATION:
        rep_factor = GOOD_REPUTATION_BOOST
    elif reputation < BAD_REPUTATION:
        rep_factor = BAD_REPUTATION_DROP
    else:
        rep_factor = 1.0

    demand = {}
    for shoe in base_demand:
        # Compare our price to the competitor's to see if we're too high or too low.
        ratio = store_prices[shoe] / competitor_prices[shoe]
        if ratio > PRICE_HIGH_RATIO:
            price_factor = HIGH_PRICE_DROP
        elif ratio < PRICE_LOW_RATIO:
            price_factor = LOW_PRICE_BOOST
        else:
            price_factor = 1.0

        # Multiply everything together. Adding 0.5 then using int() rounds to the nearest whole number.
        demand[shoe] = int(base_demand[shoe] * price_factor * rep_factor + 0.5)
        
    return demand

def sales_summary(total_sold):
    """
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
    if wage < 0:
        raise ValueError("The wage must be a positive number")
    
    total_deduction = wage * store.employees
    
    if store.money < total_deduction:
        handle_unpaid_wages(store)
        return False
    store.money -= total_deduction
    
    print(f"Payroll: ${total_deduction}\nMoney remaining: ${store.money}")
    return True

def handle_unpaid_wages(store, wage=40):
    """Let the player fire employees or declare bankruptcy.

    Args:
        store (Store): The store with its money and employee count.
        wage (int): Payment per employee.

    Returns:
        bool: False for bankruptcy, True when payroll becomes affordable.

    Side effects:
        May reduce store.employees.
    """
    while store.money < wage * store.employees:
        choice = input("Can't afford payroll. Enter 'fire' or 'bankrupt': ")

        if choice == "bankrupt":
            print("You filed for bankruptcy. Game over.")
            return False
        elif choice == "fire" and store.employees > 0:
            store.employees -= 1
            print(f"Employees remaining: {store.employees}")

    return True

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
    store = Store()
    buy_stock(store)
    result = maintain_store(store.inventory, 15, store.cleanliness)
    print(result)
    print(store.inventory)

    paid = employee_wages(store)

    if paid == False:
        can_continue = handle_unpaid_wages(store)

        if can_continue == False:
            return

        employee_wages(store)

def print_summary(total_sold, won):
    """Print the best and worst selling shoes at the end of the game.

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

        
        
if __name__ == "__main__":
    day = 0
    employees = int(input("How many employees would you like to start with? "))
    store = Store(employees)
    total_sold = {shoe: 0 for shoe in store.inventory}   # NEW - permanent: tracks sales for the summary
    bankrupt = False                                      # NEW - permanent: remembers how the game ended
    print("\n--- Welcome to your shoe store! ---")

    while store.money > 500:
        day += 1
        print(f"\nDay: {day}")
        for customer in generate_customers(store):
            print(customer)

        buy_stock(store)
        cleaning_mins = int(input("\nHow many minutes will you clean? "))

        result = maintain_store(store.inventory, cleaning_mins,
                                store.cleanliness)

        store.cleanliness = result["cleanliness"]
        print("\nStore maintenance results:")
        print(result)
        print("\nCurrent inventory:")
        for shoe, stock in store.inventory.items():
            print(f"{shoe}: {stock}")

        print("\n--- Set today's prices ---")                
        for shoe in store.prices:                           
            answer = input(f"Price for {shoe} (now ${store.prices[shoe]}), Enter to keep: ")  
            if answer:                                        
                store.prices[shoe] = int(answer)              

        demand = calculate_market_demand(store.prices, COMPETITOR_PRICES, BASE_DEMAND, store.reputation)  
       

        hire = int(
            input("\nHow many additional employees would you like to hire? "))

        big_decisions(store, hire, 400, 300, 5)

        paid = employee_wages(store)
        if paid == False:
            bankrupt = True                                    
            break

        print("\n--- End of day ---")
        print(f"Money: ${store.money}")
        print(f"Employees: {store.employees}")

    print_summary(total_sold, won=not bankrupt)               