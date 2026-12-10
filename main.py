
#Warehouse Simulator
import json
import logging

logging.basicConfig(
    filename="Warehouse.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s "
)

class Product:
    id_counter = 0

    def __init__(self, name, price, quantity, supplier_name, product_id=None):
        self.name = name
        self.price = price
        self.__quantity = quantity
        self.supplier_name = supplier_name

        if product_id is None:
            Product.id_counter += 1
            self.product_id = Product.id_counter
        else:
            self.product_id = product_id
            Product.id_counter = max(Product.id_counter, product_id)

    def to_dict(self):
        return {
            "name": self.name,
            "price": self.price,
            "quantity": self._Product__quantity,
            "supplier_name": self.supplier_name,
            "product_id": self.product_id
        }

    @staticmethod
    def Update_price():
        name_first = input("Enter Product`s name: ")

        for i in warehouse_storer:
            if i.name == name_first:
                try:
                    price_update = int(input("Enter price: "))

                    if price_update <= 10:
                        print("Price too low.")
                        return

                    if price_update > 100000:
                        print("Price too high")
                        return

                    if price_update == i.price:
                        print("Price is unchanged.")
                        return

                    i.price = price_update
                    json_save()
                    logging.info(f"Change the price of {name_first} to ₹{price_update}")
                    return price_update

                except ValueError:
                    print("Invalid")
                    return

        print("Product not found.")
        return

    @staticmethod
    def Update_quantity():
        name_first = input("Enter Product`s name: ")

        for i in warehouse_storer:
            if i.name == name_first:
                try:
                    quantity_update = int(input("Enter quantity: "))

                    if quantity_update <= 0:
                        print("Quantity must be a positive.")
                        return

                    if quantity_update == i.quantity:
                        print("Quantity is unchanged.")
                        return

                    if quantity_update > 10000:
                        print("Too high, set it at a reasonable range")
                        return

                    if quantity_update <= 10:
                        print("Quantity too low")
                        return

                    i.quantity = quantity_update
                    json_save()
                    logging.info(f"Quantity of {name_first}= {quantity_update}")
                    return quantity_update

                except ValueError:
                    print("Invalid")
                    return

        print("Product not found.")
        return

    @property
    def quantity(self):
        return self.__quantity

    @quantity.setter
    def quantity(self, value):
        self.__quantity = value

    @staticmethod
    def is_low_stock():
        found = False

        for i in warehouse_storer:
            if i.quantity <= 25:
                print(f"{i.name} = {i.quantity}")
                found = True

        if not found:
            print("No products with low stock")
            return

    def show_products(self):
        print(f"\nName: {self.name}")
        print(f"Price: ₹{self.price}")
        print(f"Quantity: {self.quantity}")
        print(f"Supplier Name: {self.supplier_name}")
        print(f"Product Id: {self.product_id}")


#=======================json_warehouse========================
try:
    with open("Warehouse.json", "r") as file:
        data = json.load(file)
        warehouse_storer = [Product(**i) for i in data]

except (FileNotFoundError, json.JSONDecodeError):
    warehouse_storer = []


def json_save():
    with open("Warehouse.json", "w") as file:
        json.dump([p.to_dict() for p in warehouse_storer], file, indent=4)

#=========================================================


#=====================supplier_class===================================
class Supply_products:
    supply_id = 0

    def __init__(self, name, phone, email, address, product, supplier_id=None):
        self.name = name
        self.phone = phone
        self.email = email
        self.address = address
        self.product = product

        if supplier_id is None:
            Supply_products.supply_id += 1
            self.supplier_id = Supply_products.supply_id
        else:
            self.supplier_id = supplier_id
            Supply_products.supply_id = max(Supply_products.supply_id, supplier_id)

    def dict_to(self):
        return {
            "name": self.name,
            "phone": self.phone,
            "email": self.email,
            "address": self.address,
            "product": self.product,
            "supplier_id": self.supplier_id
        }

    def view_supply(self):
        print(f"\nName: {self.name}")
        print(f"Phone: {self.phone}")
        print(f"Email: {self.email}")
        print(f"Address: {self.address}")
        print(f"Product: {self.product}")
        print(f"Supplier Id: {self.supplier_id}")

    @staticmethod
    def update_name():
        try:
            confirm_id = int(input("Enter supplier Id: "))
        except ValueError:
            print("Id must be a integer.")
            return

        for i in supplier_info:
            if confirm_id == i.supplier_id:
                now_name = input("Enter New name: ").strip()

                if not now_name:
                    print("Invalid.")
                    return

                for j in supplier_info:
                    if j.name.lower() == now_name.lower():
                        if j.supplier_id != confirm_id:
                            print("This name already exist.")
                            return

                previous_name = i.name
                i.name = now_name

                for j in warehouse_storer:
                    if j.supplier_name == previous_name:
                        j.supplier_name = now_name

                supply_json()
                json_save()
                logging.info(f"Change {previous_name} name to {now_name}")
                return now_name

        print("Account not found.")
        return

    #==============================================================

    @staticmethod
    def update_email():
        try:
            confirm_id = int(input("Enter supplier Id: "))
        except ValueError:
            print("Id must be a integer.")
            return

        for i in supplier_info:
            if i.supplier_id == confirm_id:
                now_email = input("Enter new email: ").strip()

                if not now_email:
                    print("Invalid")
                    return

                if now_email == i.email:
                    print("Email is unchanged")
                    return

                if (
                    "@" not in now_email
                    or now_email.startswith("@")
                    or now_email.count("@") != 1
                    or "." not in now_email.split("@")[1]
                    or now_email.endswith(".")
                    or not now_email.endswith("com")
                ):
                    print("A email must contain a '@' and '.' in the middle and 'com' in the end.")
                    return

                i.email = now_email
                supply_json()
                logging.info(f"changed email of id: {confirm_id}")
                return now_email

        print("Account not found.")
        return

    #========================================================

    @staticmethod
    def update_product():
        try:
            confirm_id = int(input("Enter ID: "))
        except ValueError:
            print("Id must contain integer: ")
            return

        for i in supplier_info:
            if i.supplier_id == confirm_id:
                now_product = input("Enter product: ").strip()

                if not now_product:
                    print("Invalid")
                    return

                if now_product == i.product:
                    print("Product is unchanged.")
                    return

                if not now_product.replace(" ", "").isalpha():
                    print("A product must contain letters.")
                    return

                i.product = now_product
                supply_json()
                logging.info(f"Changed the name of product id:{confirm_id} to {now_product}")
                return now_product

        print("Account not found.")
        return


#=======================supplier_json ================================
try:
    with open("Supplier.json", "r") as file:
        data = json.load(file)
        supplier_info = [Supply_products(**i) for i in data]

except (FileNotFoundError, json.JSONDecodeError):
    supplier_info = []


def supply_json():
    with open("Supplier.json", "w") as file:
        json.dump([q.dict_to() for q in supplier_info], file, indent=4)

#=====================================================================


#======================Main_Functions==================================
class Warehouse:

    #First make the supplier function
    def add_supplier(self):
        supplier_name = input("\nEnter Name: ").strip()

        if not supplier_name:
            print("Invalid")
            return

        for i in supplier_info:
            if i.name.lower() == supplier_name.lower():
                print("Register name already exists.")
                return

        #===========================
        supplier_phone = input("Register a phone number: ")

        if len(supplier_phone) != 8 or not supplier_phone.isdigit():
            print("Enter a 8 digit number.")
            return

        for i in supplier_info:
            if i.phone == supplier_phone:
                print("Register number already exist.")
                return

        #===================================
        supplier_email = input("Register a email: ")

        for i in supplier_info:
            if i.email == supplier_email:
                print("Register email already exists.")
                return

        if "@" not in supplier_email or not supplier_email.endswith("com"):
            print("A email must contain '@' and 'com'.")
            return

        #===============================================
        supplier_address = input("Enter address: ").strip()

        if not supplier_address:
            print("Invalid")
            return

        #==========================================
        supplier_product = input("Enter product: ").strip()

        if not supplier_product:
            print("Invalid")
            return

        #===============================
        supply_creation = Supply_products(
            supplier_name,
            supplier_phone,
            supplier_email,
            supplier_address,
            supplier_product
        )

        supplier_info.append(supply_creation)
        print("\nSupplier Created")
        supply_json()
        logging.info("Successfully create supplier.")
        return supply_creation

    #================================================

    def add_product(self):
        product_name = input("Enter name: ").strip()

        if not product_name:
            print("Invalid")
            return

        for i in warehouse_storer:
            if i.name == product_name:
                print("Given name already exist.")
                return

        #=========================================
        try:
            product_price = int(input("Enter Price: "))

            if product_price <= 0:
                print("Price must be positive.")
                return

            if product_price > 100000:
                print("Too high, set it at a reasonable range")
                return

            if product_price <= 10:
                print("Price too low")
                return

        except ValueError:
            print("Invalid")
            return

        #=====================================================
        try:
            product_quantity = int(input("Enter quantity: "))

            if product_quantity <= 0:
                print("Quantity must be positive.")
                return

            if product_quantity > 10000:
                print("Too high, set it at a reasonable range")
                return

            if product_quantity <= 10:
                print("Quantity too low")
                return

        except ValueError:
            print("Invalid")
            return

        #=======================================================
        supplier_checker = input(
            "\nDo you have a register supplier"
            "(yes/no): "
        ).strip().lower()

        if supplier_checker == "no":
            supplier = self.add_supplier()

            if supplier is None:
                print("supplier Registration failed.")
                return

            # FIX: Use the newly registered supplier.
            supplier = supplier.name

        elif supplier_checker == "yes":

            if not supplier_info:
                print("No registered Supplier.")
                return

            for i in supplier_info:
                print(i.supplier_id, i.name)

            try:
                id_enter = int(input("\nEnter ID: "))

                for i in supplier_info:
                    if i.supplier_id == id_enter:
                        supplier = i.name
                        break

                else:
                    print("product not found.")
                    return

            except ValueError:
                print("Invalid")
                return

        else:
            print("Invalid")
            return

        #==================================
        product_creation = Product(
            product_name,
            product_price,
            product_quantity,
            supplier
        )

        warehouse_storer.append(product_creation)
        json_save()
        logging.info("Successfuly created a product.")
        print("Product created.")
        return product_creation

    #=======================================================================================

    def view_supplier(self):
        if not supplier_info:
            print("No supplier register yet.")
            return

        for i in supplier_info:
            i.view_supply()

    #=========================================

    def updating_supplier(self):
        print("\n======supplier_update=======")
        print("\n1. Update name")
        print("2. Update email")
        print("3. Update Product")

        choose_supplier_update = input("Choose: ")

        if choose_supplier_update == "1":
            Supply_products.update_name()

        elif choose_supplier_update == "2":
            Supply_products.update_email()

        elif choose_supplier_update == "3":
            Supply_products.update_product()

        else:
            print("Invalid, choose the options given above.")
            return

    #====================================================

    def view_products(self):
        if not warehouse_storer:
            print("No product register yet.")
            return

        else:
            for i in warehouse_storer:
                i.show_products()

    #=====================================

    def updating_products(self):
        print("\n=====Product Update======")
        print("\n1. Update price")
        print("2. Update quantity")

        choose_product_update = input("Choose: ")

        if choose_product_update == "1":
            Product.Update_price()

        elif choose_product_update == "2":
            Product.Update_quantity()

        else:
            print("Invalid, choose from the options given above.")
            return

    #=========================================================

    def check_lowstock(self):
        Product.is_low_stock()

    #=============================


class custom_one_because_the_lack_of_space:

    @staticmethod
    def delete_supplier():
        print("\n======Delete Supplier======")

        try:
            confirm_id = int(input("\nEnter supplier Id: "))
        except ValueError:
            print("Id must contain integer.")
            return

        for i in supplier_info:
            if i.supplier_id == confirm_id:

                for j in warehouse_storer:
                    if j.supplier_name == i.name:
                        print("Cannot delete. Supplier is being used by a product.")
                        return

                supplier_info.remove(i)
                supply_json()
                logging.info(f"Delete the supplier of id: {confirm_id}")
                print(f"Delete the supplier of id: {confirm_id}")
                return

        else:
            print("No account found.")
            return

    #=================================================================================

    @staticmethod
    def delete_product():
        print("\n======Delete Product======")

        try:
            confirm_id = int(input("Enter product Id: "))
        except ValueError:
            print("Id must contain integer.")
            return

        for i in warehouse_storer:
            if i.product_id == confirm_id:
                warehouse_storer.remove(i)
                json_save()
                logging.info(f"Delete the product of Id: {confirm_id}")
                print(f"Delete the product of Id: {confirm_id}")
                return confirm_id

        else:
            print("No account found.")
            return


#==========================================================================================
#==========================================================================================

warehouse = Warehouse()
custom = custom_one_because_the_lack_of_space()

while True:
    print("\n=====WareHouse Simulator======")
    print("\n1. Add product")
    print("2.Update product")
    print("3.View product")
    print("4.Delete Product")
    print("5.View low stock")
    print("6.Add supplier")
    print("7.Update supplier")
    print("8.View supplier")
    print("9.Delete Supplier")
    print("10.Exit")

    warehouse_option_choose = input("Choose: ")

    if warehouse_option_choose == "1":
        warehouse.add_product()

    elif warehouse_option_choose == "2":
        warehouse.updating_products()

    elif warehouse_option_choose == "3":
        warehouse.view_products()

    elif warehouse_option_choose == "4":
        custom.delete_product()

    elif warehouse_option_choose == "5":
        warehouse.check_lowstock()

    elif warehouse_option_choose == "6":
        warehouse.add_supplier()

    elif warehouse_option_choose == "7":
        warehouse.updating_supplier()

    elif warehouse_option_choose == "8":
        warehouse.view_supplier()

    elif warehouse_option_choose == "9":
        custom.delete_supplier()

    elif warehouse_option_choose == "10":
        break

    else:
        print("Bye bye")
