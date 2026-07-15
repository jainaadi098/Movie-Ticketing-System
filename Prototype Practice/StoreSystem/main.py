from billing import *
from inventory import *

def block_one():
    name=str(input("Enter the name : "))
    
    while True:
        show_items()
        r_item=str(input("Enter the item : "))
        r_qty=int(input("Enter the quantity : "))
        if r_item=="Stop"or r_qty=='Stop':
            return 0
        if request_items(r_item,r_qty,item_qty):
            print("Request Granted")
            it_cost=bill_item(r_item,r_qty,item_cost)
            print(f"The cost of {r_qty} {r_item} is {it_cost}")
            yn=str(input("y/n :"))
            if yn=='y':
                remove_items(r_item,r_qty,item_qty)
            else:
                print("Cancelled")
            break
        else:
            print("Request Denied")

block_one()
            