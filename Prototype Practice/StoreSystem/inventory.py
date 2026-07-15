# name .  price , qty
# main.py mein database kuch aisa dikhega
item_qty = {
    "Dell G15 Laptop": 5,
    "Mechanical Mouse": 15,
    "Mechanical Keyboard": 10,
    "Cooling Pad": 8
}

def show_items():
    for i in item_qty:
        print(i,item_qty[i])


def request_items(r_item,r_qty,item_qty):
    if r_item in item_qty:
        if item_qty[r_item]>=r_qty:
            return True  # Request Granted
        else:
            return False # Request Denied : Not enough qty
    else:
        return False # Request Denied : Not register item

def remove_items(r_item,r_qty,item_qty):
    item_qty[r_item]-=r_qty
    return item_qty


