due_book = {}

def due_report (due_book, msg):
    total_due = 0
    print()
    print("-----------------------")
    print("  !! Due Details !!")
    print("-----------------------")    
    for name, due in due_book.items():
        print(f"| {name:<10} | {due:>5} |")
        total_due += due
    print("-----------------------")
    print(f"Total due: {total_due:>8}")
    print()
    print(msg)
    print()

def add_due (due_book, name, new_due):
    if name in due_book:
        due_book[name] = due_book[name] + new_due
        msg = f"BDT {new_due} is added to {name}"
        due_report(due_book, msg)
    else:
        due_book[name] = new_due
        msg = f"BDT {new_due} is added with name: {name}"
        due_report(due_book, msg)
        
def pay_due (due_book, name, amount = None):
    if name in due_book:
        if amount == None:
            due_book[name] = 0
            money_back = 0
        elif amount > due_book[name]:
            money_back = amount - due_book[name]
            due_book[name] = 0            
        else:
            due_book[name] = due_book[name] - amount
            money_back = 0
                
        if due_book[name] == 0 and money_back == 0:
            del due_book[name]
            msg = f"All dues of {name} is paid."
        elif due_book[name] == 0 and money_back > 0:
            del due_book[name]
            msg = f"All dues of {name} is paid. \n{name} will get BDT {money_back} back."
        else:
            msg = f"{name} has {due_book[name]} more dues."
            
        due_report(due_book, msg)

    else:
        msg = "ERROR! Name not found in the Due Book"
        due_report(due_book, msg)
        
def get_amount (msg, opt):
    while True:
        value = input(msg)
        if opt == 1:
            if value.isdigit():
                value = int(value)
                if value > 0:
                    return int(value)
                else:
                    print("Enter a positive value as amount.")
            else:
                print("Amount must be integer value.")
        elif opt == 3:
            if value == "":
                value = None
                return value
            else:
                if value.isdigit():
                    value = int(value)
                    if value > 0:
                        return int(value)
                    else:
                        print("Enter a positive value as amount.")
                else:
                    print("Amount must be integer value.")

def total_due (due_book):
    total_amount = 0
    for name, value in due_book.items():
        total_amount += value
    msg = f"Total due amount is BDT {total_amount}"
    due_report(due_book, msg)
        
def top_debtor (due_book):
    top_value = 0
    for name, value in due_book.items():
        if int(value) > top_value:
            top_value = int(value)
    for name, value in due_book.items():
        if value == top_value:
            print(f"{name} => {value}")
            
# def add_many_dues(due_book, **bulk_value):
#     for name, value in bulk_value.items():
#         add_due (due_book, name, value)
    

while True:
    print("1. Add Due")
    print("2. Bulk Entry")
    print("3. Pay Due")
    print("4. Total Due")
    print("5. Due Details")
    print("6. Top Debtor")
    print("7. Close")
    option = int(input("Enter your option (1-7): "))
    print()
    
    if option == 1:
        name = input("Customer Name: ")
        due = get_amount("Due Amount: ", 1)
        add_due (due_book, name, due)
    elif option == 2:
        print("Currently Inactive.")
        # count = int(input("Total Number of Entry: "))
        # bulk_entry = {}
        # for i in range(count):
        #     name = input("Customer Name: ")
        #     due = (get_amount("Due Amount: ", 1))
        #     bulk_entry[name] = due
        # add_many_dues (due_book, bulk_value=bulk_entry)
    elif option == 3:
        name = input("Customer Name: ")
        amount = get_amount("Amount Paid: ", 3)
        pay_due(due_book, name, amount)
    elif option == 4:
        total_due(due_book)
    elif option == 5:
        due_report(due_book, "")
    elif option == 6:
        top_debtor(due_book)
    elif option == 7:
        break
    else:
        print("Enter correct option.")
