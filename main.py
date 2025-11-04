class Vehcile:
    total_vechiles = 0
    def __init__(self,vehicle_id,brand,model,rental_price_per_day):
        self.vehicle_id = str(vehicle_id)
        self.brand = str(brand)
        self.model = str(model)
        self.rental_price_per_day = float(rental_price_per_day)
        self.is_rented = False
        Vehcile.total_vechiles +=1

    def rent(self):
        if not self.is_rented:
            self.is_rented = True
            return True
        else:
            return f"Car already rented"

    def return_vhecile(self):
        self.is_rented = False
        return f"Vehcile is free right now"


    def calculate_rental_cost(self,day):
        return self.rental_price_per_day * 5

    def get_details(self):
        return f"{self.brand} - {self.model} - {self.rental_price_per_day}"

    
class Car(Vehcile):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day,num_doors):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.num_doors = num_doors

    def get_details(self):
        base =  super().get_details()
        return f"{base} {self.num_doors}"
    
    def calculate_rental_cost(self, day):
        t_rent =  super().calculate_rental_cost(day)
        return t_rent * 1.0
    
    def rent(self):
        return super().rent()

class Motorcycle(Vehcile):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day,engine_cc):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.engine_cc = engine_cc


    def get_details(self):
        base =  super().get_details()
        return f"{base} - {self.engine_cc} - {self.vehicle_id} - {self.is_rented} "
    
    def calculate_rental_cost(self, day):
        t_Rent =  super().calculate_rental_cost(day)
        return t_Rent * 0.7
    


class Truck(Vehcile):
    def __init__(self, vehicle_id, brand, model, rental_price_per_day, cargo_capacity_tons):
        super().__init__(vehicle_id, brand, model, rental_price_per_day)
        self.cargo_capacity_tons = cargo_capacity_tons

        
    def get_details(self):
        base =  super().get_details()
        return f"{base} - {self.cargo_capacity_tons} - {self.cargo_capacity_tons}"
    
    def calculate_rental_cost(self, day):
        t_Rent =  super().calculate_rental_cost(day)
        return t_Rent * 1.5
    

car = Car("V001","toyota","Camry",50,4)
motorcycle = Motorcycle("V002","Harley","Street 750",40,750)
truck = Truck("V003","Ford","F-150",80,2.5)


car.rent()
print(car.is_rented)

cost = car.calculate_rental_cost(5)

print(f"Rental cost for 5 days: ${cost}")

print(motorcycle.get_details()) # not impelemented in right way


car.return_vhecile()
print(car.is_rented)

print(f"Total vehicles: {Vehcile.total_vechiles}")



# Problem 2


class CustomRange:
    def __init__(self, start , stop = None , step = 1):
        if stop is None:
            self.stop = start
            self.start = 0
        else:
            self.start = start
            self.stop = stop
        
        self.step = step
        self.reset()


    def reset(self):
        self.current = self.start
        self.going_up = self.step > 0

    
    def __iter__(self):
        return self
    
    def __next__(self):
        value_to_return = self.current

        if self.going_up:
            if value_to_return >= self.stop:
                raise StopIteration
            self.current += self.step
            return value_to_return
        else:
            if value_to_return <= self.stop:
                raise StopIteration
            self.current += self.step
            return value_to_return
        

# *************************************************************************************

# problem 3

def read_file_lines(filename):
    with open(filename,"r") as f:
        for line in f:
            yield line

def filter_lines(lines,keyword):
    for line in lines:
        if keyword in line:
            yield line

def strip_lines(lines):
    for line in lines:
        yield line.strip()

def number_lines(lines):
    for i,line in enumerate(lines,start=1):
        yield f"{i} {line}"

def chunk_lines(lines,size):
    chunk = []
    for line in lines:
        chunk.append(line)
        if len(chunk) == size:
            yield chunk
            chunk = []
    if chunk:
        yield chunk



print("All lines:")
for line in read_file_lines('sample.txt'):
    print(repr(line))

# ******************************************

print("\nFiltered lines (containing 'Python'):")
lines = read_file_lines('test.txt')
filtered = filter_lines(lines, 'Python')
stripped = strip_lines(filtered)
for line in stripped:
    print(line)


print("\nNumbered lines:")
lines = read_file_lines('test.txt')
stripped = strip_lines(lines)
numbered = number_lines(stripped)
for line in numbered:
    print(line)


print("\nChunked lines (size 2):")
lines = read_file_lines('test.txt')
stripped = strip_lines(lines)
chunked = chunk_lines(stripped, 2)
for chunk in chunked:
    print(chunk)




# ***************************************************************************************

import time 


def timer(fun):
    def wrapper():
        start = time.time()
        result = fun()
        end = time.time()
        print(f"you slept for {end-start}")
        return result
    return wrapper




def logger(func):
    def wrapper(*args, **kwargs):
        print(f"[LOGGER] Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"[LOGGER] {func.__name__} returned {result}")
        return result
    return wrapper


@logger
def add(a, b):
    return a + b

result = add(5, 3)

print(result)


def count_calls(func):
    def wrapper(*args, **kwargs):
        wrapper.call_count += 1
        print(f" COUNT {func.__name__} has been called {wrapper.call_count} times")
        return func(*args, **kwargs)
    wrapper.call_count = 0 
    return wrapper



@count_calls
def greet(name):
    return f"Hello, {name}!"

greet("Alice")
greet("Bob")
greet("Charlie")
print(f"Total calls: {greet.call_count}")


# ***************************************************************************************

class Product:
    def __init__(self,product_id,name,price,stock,category):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = stock
        self.category = category


    def add_stock(self):
        self.stock +=1
        return self.stock

    def reduce_stock(self,amount = 1):
        if self.stock > amount:
            self.stock-=amount
        else:
            return "Product is out of stock"
        return self.stock


    def apply_discount(self,percentage):
        self.price -= self.price * (percentage * 100)
        return self.price
    

    @property
    def is_available(self):
        return self.stock > 0

    def __str__(self):
        return f"{self.name} ({self.category}) - ${self.price:.2f}"

    def __repr__(self):
        return f"Product({self.product_id!r}, {self.name!r}, {self.price!r}, {self.stock!r}, {self.category!r})"

    def __eq__(self, other):
        if isinstance(other, Product):
            return self.product_id == other.product_id
        return False


class Review:
    def __init__(self, user, rating, comment):
        self.user = user
        self.rating = rating
        self.comment = comment

    def is_positive(self):
        return self.rating >= 4





class ProductWithReview(Product):
    def __init__(self, product_id, name, price, stock, category):
        super().__init__(product_id, name, price, stock, category)
        self.reivew = []


    def add_review(self):
        for review in self.reivew:
            if review not in self.review:
                self.reivew.append(review)
            else:
                return "Review already exsist"

    def average_rating(self):
        if not self.reivew:
            return 0
        else:
            for r in self.reivew:
                Avg = sum(r) / len(self.reivew)
            return Avg

    def get_review_summary(self):
        total_review = len(self.reivew)
        avg = self.average_rating()
        return f"{self.name} has {total_review} reviews with an average rating of {avg:.1f}"
    


class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, product, quantity=1):
        if product in self.items:
            self.items[product] += quantity
        else:
            self.items[product] = quantity

    def remove_item(self, product):
        if product in self.items:
            del self.items[product]

    def update_quantity(self, product, quantity):
        if product in self.items:
            if quantity <= 0:
                self.remove_item(product)
            else:
                self.items[product] = quantity

    def get_total(self):
        return sum(product.price * quantity for product, quantity in self.items.items())

    def clear(self):
        self.items.clear()

    def __len__(self):
        return sum(self.items.values())



