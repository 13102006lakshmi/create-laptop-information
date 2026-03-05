class Laptop:
    def __init__(self, brand, processor, ram, storage):
        self.brand = brand
        self.processor = processor
        self.ram = ram
        self.storage = storage

    def show_laptop(self):
        print("Laptop Brand:", self.brand)
        print("Processor:", self.processor)
        print("RAM:", self.ram)
        print("Storage:", self.storage)


# Create laptop object
my_laptop = Laptop("HP", "Intel i3", "4GB", "1TB")

# Display laptop details
my_laptop.show_laptop()