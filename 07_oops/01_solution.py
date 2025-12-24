# structure of the class
class Car:
    total=0
    # init is constructor
    def __init__(self,brand,model):
        self.__brand=brand  #__ this make the attribute private only accessed inside the class
        self.__model=model
        Car.total+=1
        
    def get_brand(self):
        return self.__brand
    
    def full_name(self):
        return f"{self.__brand}{self.__model}"
    
    # poymorphism
    def fuel_type(self):
        return "petrol or diesel"
    
    # static method only allow class to access them it doesnot required self(linkage)
    @staticmethod
    def general():
        return "cars are maens of transport"
    
    @property
    def model(self):
        return self.__model
    
# INHERITENCE
class ElectricCar(Car):
    def __init__(self, brand, model,battery_size):
        # below given code help to access the parent attribute value
        super().__init__(brand,model)
        self.battery_size=battery_size
    
    #polymorphism
    def fuel_type(self):
        return "electric charge"
        
        
# encapsulation
# kisi bhi  chiz ko private ker dena is encapsulation


# multiple inheritence
class battery:
      def battery_info(self):
          return "this is battery"
          

class engine:
      def engine_info(self):
          return "this is engine"

class electriccar(battery,engine,Car):
      pass
  
my_Tasla=electriccar("Tasla","model majdoor")
print(my_Tasla.battery_info())
print(my_Tasla.engine_info())
      
    
# creating and accesing the class using objects
# my_car=Car("toyota","corolla",160000)
# print(my_car.brand)
# print(my_car.model)
# print(my_car.price)

# calling the function
# print(my_car.full_name())


# accessing inherited classes
my_tesla=ElectricCar("Tesla","model s","85kwh")
# print(my_tesla.full_name())
# print(my_tesla.get_brand())

safari=Car("tata","siyara")
print(safari.fuel_type())
print(my_tesla.fuel_type())


# printing total no. of car
print(Car.total)

# accessing staticmethod
# this can not be accessed bhai the objects
# @staticmethod is known as dacorators this helps to apply the conditions that we need at that time
print(Car.general())



# making the model read only
# to do this we use decorator @property
print(safari.model)


# proof that my_tesla is instence of  both car and electric car
print(isinstance(my_tesla,Car))
print(isinstance(my_tesla,ElectricCar))