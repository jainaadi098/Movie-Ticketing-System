# Dusri Dictionary: Sirf Cost (Price) track karne ke liye
item_cost = {
    "Dell G15 Laptop": 75000,
    "Mechanical Mouse": 1200,
    "Mechanical Keyboard": 3000,
    "Cooling Pad": 800
}

def bill_item(r_item,r_qty,item_cost):
    return item_cost[r_item]*r_qty

