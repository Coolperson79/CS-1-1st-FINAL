import yfinance as yf
import json

def main(): # Main, but also holds the game loop
    print("===========================================\n                Welcome                    \n                   to                      \n                PYstreet                   \n===========================================\n")
    game = 1
    with open("info.json", "r", encoding = "utf-8") as info:
        fullinfo_json = json.load(info)

    while game == 1:
        game = funstuff(fullinfo_json)
    update_json(fullinfo_json)

def realstuff(arg):

    # this is a bunch of random yfinance stuff that gets various information about it
     
    try:
        if arg == 0:
            stkpick = input("Pick your STK: ")
        else:
            stkpick = arg
        x = yf.Ticker(stkpick)
        live_price = x.fast_info.last_price
        previous_close = x.fast_info.previous_close
        print(f"{stkpick} is worth ${live_price:.2f}. At the previous close it was worth ${previous_close:.2f}.") 
        lpc = {"currentprice": round(live_price, 2), "Lastclose": round(previous_close, 2), "stock": stkpick} #REALLY IMPORTANT
        return lpc
    
    # Doesn't crash if you pick an invalid stock

    except Exception:
        print("Error: Invalid Stock")
        return "fail"

def funstuff(info_json):
    #Simple menu
    option = input("\nPick an option:\n1. Buy Stock\n2. Sell Stock\n3. Check info\n4. Exit\n  >")
    if option == "3":
        portfolio = portfolio_value(info_json)
        print(f"your portfolio is worth ${portfolio}")
        return 1

    if option == "1":
        success = buystock(info_json)
        if success == "invalid funds":
            print("Error: Invalid Funds")
        elif success == "yes":
            print("Purchase successful")
        return 1

    if option == "2":
        success = sellstock(info_json)
        print(success)
        return 1

    if option == "4":
        print("Goodbye")
        return "end"
    
    else:
        print("Invalid Option: Please use the numbers next to the name.")
        return 1
    
def buystock(info): # func that buys the stock and adds it to the json list
    stock_info = realstuff(0)
    if stock_info == "fail":
        return "fail"

    num_stock = int(input("How many stocks would you like to buy: "))
    
    # checks if the stock is already bought
    real = ""
    for i in info.keys():
        if i == stock_info["stock"]:
            real = "yes"

    # takes out money

    spend_amnt = num_stock * stock_info["currentprice"]
    if spend_amnt > info["money"]:
        return "invalid funds" 
    else:
        info["money"] -= spend_amnt
    
    # makes the new stock

    if real != "yes":
        info[stock_info["stock"]] = num_stock
        return "yes"

    # adds to the old stock

    elif real == "yes":
        info[stock_info["stock"]] += num_stock
        return "yes"


def sellstock(info): # func that sells the stock and removes it from the json list
    
    stock_info = realstuff(0)
    if stock_info == "fail":
        return "fail"

    # asks for the ammount you would like to sell

    num_sell = int(input("How many stocks would you like to purchase: "))
    if num_sell > info[stock_info["stock"]]:
        return "Error: not enough stocks"

    # removes the stocks from your account
    else:
        info[stock_info["stock"]] -= num_sell

    # adds the money to your account
        money_add = num_sell * stock_info["currentprice"]
        info["money"] += money_add

def update_json(update): # func that updates info.json for future use
    with open("info.json", "w", encoding = "utf-8") as info:
        json.dump(update, info, indent = 4)

def portfolio_value(info_json):
    for item, ammount in info_json.items():
        if item != "money":
            portfolio_price = 0
            stock_info = realstuff(item)
            stock_price = stock_info["currentprice"] * ammount
            portfolio_price += stock_price
    print(info_json["money"])
    return portfolio_price


main()
