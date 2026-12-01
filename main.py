from add_product import add_product
from display_item import display_items
from search_item import search_item
from delete_item import delete_item
from show_categories import show_categories
from update_item import update_item 
from generate_report import generate_report
#Main Function : Main driven program

def main():
    while True:
        print("\n" + "*"*45)
        print(" Grocery Management System")
        print("\n" + "*" * 45)
        print("1. Add Item")
        print("2. Search Item")
        print("3. Update Item")
        print("4. Delete Item")
        print("5. Display All Items")
        print("6. Show Categories")
        print("7. Generate Report")
        print("0. Exit") 
        
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_product()
        elif choice == "2":
            search_item()
        elif choice == "3":
            update_item()
        elif choice == "4":
            delete_item()
        elif choice == "5":
            display_items()
        elif choice == "6":
            show_categories()
        elif choice == "7":
            generate_report()
        elif choice == "0":
            print("Exiting the program.")
            break
        else:
            print("Invalid option. Please try again.")

# Start the program
if __name__ == "__main__":
    main()
