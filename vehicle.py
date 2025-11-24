class vehicle:
    fuel="petrol"
    def __init__(self,max_speed,mileage):
        self.max_speed=max_speed
        self.mileage=mileage

bmw=vehicle("140kmph","40kmpl")
audi=vehicle("180kmph","30kmpl")

print("bwm speed is",bmw.max_speed,"and mileage is",bmw.mileage,"it runs on",bmw.fuel)
print("audi speed is",audi.max_speed,"and mileage is",audi.mileage,"it runs on",audi.fuel)