class Shooping:
    count =0


    def __init__(self,name,price):
        self.name=name
        self.price=price
        Shooping.count += 1

    def get_info(self):
        print(f"price of {self.name} is Rs. {self.price}")

    @classmethod
    def get_count(cls):
        print(f"Total product in store : {cls.count}")

    @staticmethod
    def calc_discount(price, discount):
        print(f"discount price = {price - (price * discount/100)}")

p1=Shooping("iphone", 67_000)
p2=Shooping("iphone1", 61_000)
p3=Shooping("iphone2", 37_000)

#p1.get_info()

#p1.calc_discount(67000, 12.5)
p1.calc_discount(p1.price, 12.5)
Shooping.get_count()