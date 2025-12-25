# class inheritance concept

# Parent Class
class Aircraft():

    def landing_gear_off(self):
        print("Landing gear is disengage")

class Boeng(Aircraft):

    def aircraft_accelarate(self):
        print("Speed Increased!")

class Jetplane(Boeng):

    def landing(self):
        print("Landing Proceed")

plane1 = Boeng()
plane1.landing_gear_off()
plane1.aircraft_accelarate()

plane2 = Jetplane()
plane2.landing()