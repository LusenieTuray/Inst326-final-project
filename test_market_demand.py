from project import calculate_market_demand
from project import sales_summary


# Test 
store_prices = {
    "sports": 100.0,
    "boots": 120.0,
    "formal": 90.0,
    "casual": 60.0
}

competitor_prices = {
    "sports": 80.0,
    "boots": 140.0,
    "formal": 90.0,
    "casual": 50.0
}

base_demand = {
    "sports": 20,
    "boots": 12,
    "formal": 10,
    "casual": 15
}

result = calculate_market_demand( store_prices, competitor_prices, base_demand, 80)

print("Test : Normal market conditions")
print(result)

assert result == {
    "sports": 18,
    "boots": 15,
    "formal": 11,
    "casual": 13
}
print("Test  passed!")



assert sales_summary({"sports": 5, "boots": 5, "formal": 2, "casual": 0}) == (["sports", "boots"], ["formal"])

# Nothing sold
assert sales_summary({"sports": 0, "boots": 0, "formal": 0, "casual": 0}) == ([], [])

# Only one shoe sold, so no worst
assert sales_summary({"sports": 4, "boots": 0, "formal": 0, "casual": 0}) == (["sports"], [])

# Everyone sold the same amount, so no worst
assert sales_summary({"sports": 3, "boots": 3, "formal": 3, "casual": 3}) == (["sports", "boots", "formal", "casual"], [])

print("Summary tests passed!")

