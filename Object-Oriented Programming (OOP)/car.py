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