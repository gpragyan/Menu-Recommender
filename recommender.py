from menu_data import MENU_DATA
import random


def get_valid_food_preference():
    """Ask the user if they eat Veg, Non-Veg or Vegan food, and keep asking until they type something valid"""
    print("\n Choose your food preference:")
    print("- Veg")
    print("- Non-Veg")
    print("- Vegan")

    while True:  # Keep looping until we get a good answer
        pref = input("Enter choice (Veg/Non-Veg/Vegan): ").strip().title()
        

        if pref in ["Veg"]:
            return "Veg"
        elif pref in ["Non-Veg", "Nonveg", "Non Veg"]:
           
            return "Non-Veg"
        elif pref == "Vegan":
            return "Vegan"
        else:
            print(" Invalid! Please enter Veg, Non-Veg, or Vegan")
            


def get_valid_cuisine():
    """Ask the user which country's food style they want, and check it's a real option"""
    print("\n Available Cuisines:")
    print("- Indian")
    print("- Nepali")
    print("- Continental")

    while True:
        cuisine = input("Choose cuisine: ").strip().title()

        if cuisine == "Indian":
            return "Indian"
        elif cuisine in ["Nepali", "Nepalese"]:
            return "Nepali"
        elif cuisine == "Continental":
            return "Continental"
        else:
            print(" Invalid cuisine! Choose from list above.")


def get_valid_taste(cuisine, food_pref):
    """
    Look inside MENU_DATA to find the taste options that match
    the cuisine and food type the user already picked,
    show them as a numbered list, and let the user pick by number or name
    """
    tastes = list(MENU_DATA[cuisine][food_pref].keys())
    

    print(f"\n Available tastes for {cuisine} {food_pref}:")

    for i, taste in enumerate(tastes, 1):
        
        print(f"  {i}. {taste}")

    while True:
        choice = input("Choose taste (number or name): ").strip().title()

        if choice.isdigit() and 1 <= int(choice) <= len(tastes):
            
            return tastes[int(choice) - 1]
        elif choice in tastes:
            
            return choice
        else:
            print(" Invalid taste! Choose from list.")


def get_customization():
    """Let the user add a special request, like 'extra cheese' — this step is optional"""
    print("\n Optional Customizations:")
    print("- extra cheese")
    print("- less oil")
    print("- no onion")
    print("- gluten-free")

    custom = input("Enter customization or press Enter for none: ").strip()
    return custom if custom else "Standard preparation"
    


def recommend_menu_items(cuisine, food_pref, taste, customization):
    """
    Pick a few random dishes that match everything the user chose,
    and print them out nicely with prices
    """
    dishes = MENU_DATA[cuisine][food_pref][taste]
    

    dishes_list = list(dishes.items())
    

    num_recs = min(3, len(dishes_list))
    

    recommendations = random.sample(dishes_list, num_recs)
    

    print("\n" + "═" * 60)
    print("YOUR PERFECT MENU RECOMMENDATIONS")
    print("═" * 60)
    print(f" Type: {food_pref} |  Cuisine: {cuisine} |  Taste: {taste}")
    print(f" Custom: {customization}")
    print("─" * 60)

    for i, (dish, price) in enumerate(recommendations, 1):
        
        print(f"{i}. {dish}")
        print(f"   Price: Rs. {price}")
        
        if customization != "Standard preparation":
            print(f"    Customized: {customization}")
        print()

    print("═" * 60)
    print("Enjoy your meal!")