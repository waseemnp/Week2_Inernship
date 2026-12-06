import csv
import os
from datetime import datetime

class Product:

    def __init__(self,product_id,name,category,price,stock,reorder):
        self.product_id=product_id
        self.name=name
        self.category=category
        self.price=price
        self.stock=stock
        self.reorder =reorder

products=[]
cart=[]

def add_product():

    product_id=int(input("Enter Product ID: "))
    name=input("Enter Product Name: ")
    category=input("Enter Category: ")
    price=float(input("Enter Price: "))
    stock=int(input("Enter Stock: "))
    reorder=int(input("Enter Reorder Level: "))

    file_exists=os.path.exists("products.csv")
    with open("products.csv","a",newline="") as file:
        
        writer=csv.writer(file)

        if not file_exists:
            writer.writerow(["ID","Name","Category","Price","Stock","Reorder"])
        writer.writerow([product_id,name,category,price,stock,reorder])

    print("Product Saved Successfully!")

def display_products():
    if not os.path.exists("products.csv"):
        print("No Products Found!")
        return

    with open("products.csv","r") as file:
        reader=csv.reader(file)
        next(reader,None)

        print("\n--- PRODUCT LIST ---")
        for row in reader:
            print("ID:",row[0])
            print("Name:",row[1])
            print("Category:",row[2])
            print("Price:",row[3])
            print("Stock:",row[4])
            print("--------------------")

def add_to_cart():
    display_products()
    product_id=input("\nEnter Product ID: ")
    quantity=int(input("Enter Quantity: "))
    
    rows=[]
    found=False

    with open("products.csv","r") as file:
        reader=csv.DictReader(file)
        fieldnames=reader.fieldnames

        for p in reader:
            if p["ID"]==product_id:
                found=True

                if quantity<=0 or quantity>int(p["Stock"]):
                    print("Insufficient Stock!")
                    return
                total=float(p["Price"])*quantity

                with open("cart.csv","a",newline="") as cart_file:
                    writer=csv.writer(cart_file)

                    if cart_file.tell()==0:
                        writer.writerow(["Product ID","Name","Price","Quantity","Total"])
                    writer.writerow([p["ID"],p["Name"],p["Price"],quantity,total])

                p["Stock"]=str(int(p["Stock"])-quantity)
            rows.append(p)
    if found:
        with open("products.csv","w",newline="") as file:
            writer=csv.DictWriter(file,fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)

        print("Product Added To Cart!")
        print("Stock Updated Successfully!")

    else:
        print("Product Not Found!")

def display_cart():
    if not os.path.exists("cart.csv"):
            print("Cart File Is Not Avalaible!")
            return
    
    with open("cart.csv","r") as file:
        reader=csv.DictReader(file)
        cart_items=list(reader)
        if len(cart_items)==0:
            print("Cart Is Empty!")
            return

        total_amount=0
    with open("cart.csv","r") as file:
        reader=csv.DictReader(file)

        print("\n--- SHOPPING CART ---")
        for p in reader:
            print(p["Name"],"Quantity:",p["Quantity"],"Total:",p["Total"])

            total_amount += float(p["Total"])

    print("----------------------")
    print("Subtotal:Rs.",total_amount)

    if total_amount>1000:
        discount=total_amount*10/100
        print("Discount Rate: 10%")
    else:
        discount=total_amount*5/100
        print("Discount Rate: 5%")
    final_amount=total_amount-discount

    print("Discount:Rs.",discount)
    print("Final Amount:Rs.",final_amount)

def checkout():

    if not os.path.exists("cart.csv"):
        print("Cart File Is Not Avaliable!")
        return
    with open("cart.csv","r") as file:
        reader=csv.DictReader(file)
        items=list(reader)
    if len(items)==0:
        print("Cart Is Empty!")
        return

    customer=input("Enter Customer Name: ")

    invoice_id="INV-"+datetime.now().strftime("%Y%m%d%H%M%S")
    date_time=datetime.now().strftime("%d-%m-%Y %H:%M:%S")

    subtotal=0

    for p in items:
            subtotal+=float(p["Total"])

    if subtotal>1000:
        discount=subtotal*10/100
        discount_rate="10%"
    else:
        discount=subtotal*5/100
        discount_rate="5%"
    final_amount=subtotal-discount

    with open("sales_by_customer.csv","a",newline="") as file:
        writer=csv.writer(file)

        if file.tell()==0:
            writer.writerow(["Invoice ID","Date","Customer","Subtotal","Discount","Total"])
        writer.writerow([invoice_id,date_time,customer,subtotal,discount,final_amount])

    with open("sale_items.csv","a",newline="") as file:
        writer=csv.writer(file)

        if file.tell()==0:
            writer.writerow(["Invoice ID","Product ID","Name","Quantity","Price","Total"])

        for p in items:
            writer.writerow([invoice_id,p["Product ID"],p["Name"],p["Quantity"],p["Price"],p["Total"]])

    print("\n========== CUSTOMER INVOICE ==========")
    print("Invoice ID:",invoice_id)
    print("Date:",date_time)
    print("Customer:",customer)
    print("--------------------------------------")

    for p in items:
        print(p["Name"],"x",p["Quantity"],"=Rs.",p["Total"])

    print("--------------------------------------")
    print("Subtotal:Rs.",round(subtotal,2))
    print("DiscountRate:",discount_rate)
    print("Discount:Rs.",round(discount,2))
    print("Final Amount:Rs.",round(final_amount,2))
    print("======================================")

    with open("cart.csv","w",newline="") as file:
        writer=csv.writer(file)
        writer.writerow(["Product ID","Name","Price","Quantity","Total"])

    print("Invoice Generated Successfully!")
    print("Cart Cleared Successfully!")

while True:
    print("\n--- RETAIL BILLING SYSTEM ---")
    print("1.Add Product")
    print("2.Display Products")
    print("3.Add To Cart")
    print("4.View Cart")
    print("5.Generate Invoice")
    print("6.Exit")

    choice=input("Enter Your Choice: ")

    if choice=="1":
        add_product()
    elif choice=="2":
        display_products()
    elif choice=="3":
        add_to_cart()
    elif choice=="4":
        display_cart()
    elif choice=="5":
        checkout()
    elif choice=="6":
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")