from recommender import (get_valid_food_preference, get_valid_cuisine,
                         get_valid_taste, get_customization, recommend_menu_items)


def main():

    print(" Welcome to Multi-Cuisine Menu Recommender!")
    print("=" * 50)

    while True:

        food_pref = get_valid_food_preference()
        cuisine = get_valid_cuisine()

        try:

            taste = get_valid_taste(cuisine, food_pref)

        except KeyError:
            print(f"\n Sorry, no {food_pref} options availabe for {cuisine} cuisine.")
            continue

        customization = get_customization()

   
        recommend_menu_items(cuisine, food_pref, taste, customization)

        again = input("\n Would you like to get another recommendation? (yes/no): ").strip().lower()
        if again != "yes":
            print("\n Thank you for using Multi-Cuisine Menu Recommender! Enjoy your meal!")
            break
           

if __name__ == "__main__":

    try:
        main()

    except KeyboardInterrupt:
        print("\n\n Program interrupted. Exiting gracefully.")
        exit(0)
