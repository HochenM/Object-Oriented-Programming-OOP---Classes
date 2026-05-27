class Car:
    def __init__(self, make, model, year):  # Parent expects gas tank
        self.make = make
        self.model = model
        self.year = year
        self.odometer_reading = 0

    def update_odometer(self, mile):
        self.odometer_reading = mile

    def increment_odometer(self, mile):
        if mile > 0:
            self.odometer_reading += mile
        else:
            print('You cannot roll back your odometer')




class Battery:
    def __init__(self,battery_size = 40):
        self.battery_size = battery_size
    def get_range(self):
        if self.battery_size == 40:
            range = 150
        elif self.battery_size == 65:
            range = 225
            
        print(f"This car has a range of {range} miles")



        

class ElectricCar(Car):
    def __init__(self,make,model,year):
        super().__init__(make,model,year)
        self.battery = Battery()