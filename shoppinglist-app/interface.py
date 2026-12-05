import shopping_list as SL

shopping_list = SL.Shopping_List()

def interface():
    user_choice = input("(A)dd till shopping lista")
    if user_choice == "a":
        user_input = input("add item to buy")
        shopping_list.add_item(user_input)
    



    