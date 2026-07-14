class Laptop:
    storage_type="ssd"

    @classmethod
    def get_storage(cls):
        print(f"storage type {cls.storage_type}")

    def __init__(self, RAM, storage):
        self.RAM=RAM
        self.storage = storage
    
    def get_info(self): # instance methods
        print(f"laptop has {self.RAM} and it is storage {self.storage}")

    @staticmethod
    def statics(price, dicount):
        final_price = price - (price * dicount/100)
        print(f"final amount is = {final_price}")

l1= Laptop("8gb" , "256gb")
print(f"stroage of {l1.storage} is {l1.RAM}")



l1.get_info()
l1.get_storage()

l1.statics(40000, 10)

