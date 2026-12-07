class Car:
    def __init__(self, make, model, price):
        self.make = make
        self.model = model
        self.price = price

    def getMake(self):
        return self.make

    def getModel(self):
        return self.model

    def stickerPrice(self):
        return self.price

    def discountPrice(self):
        return self.price * 0.90

    def display(self):
        print("Make:", self.getMake())
        print("Model:", self.getModel())
        print("Sticker price: $",
              format(self.stickerPrice(), ",.2f"), sep="")
        print("Discount price: $",
              format(self.discountPrice(), ",.2f"), sep="")


class Sportcar(Car):
    def SportWheels(self, option):
        self.wheels = option

    def SportEngine(self, option):
        self.engine = option

    def SportInterior(self, option):
        self.interior = option

    def updatedPrice(self):
        total = self.discountPrice()

        if self.wheels == "Y":
            total += 1000

        if self.engine == "Y":
            total += 3000

        if self.interior == "Y":
            total += 2000

        return total

    def display(self):
        super().display()
        print("Sport wheels:", self.wheels)
        print("Sport engine:", self.engine)
        print("Sport interior:", self.interior)
        print("Updated price: $",
              format(self.updatedPrice(), ",.2f"), sep="")


def main():
    car1 = Car("Toyota", "Camry", 30000)
    car2 = Car("Honda", "Civic", 25000)

    sport1 = Sportcar("Ford", "Mustang", 40000)
    sport2 = Sportcar("Chevrolet", "Corvette", 70000)

    print("Car 1")
    car1.display()

    print("\nCar 2")
    car2.display()

    print("\nSportcar 1")
    sport1.SportWheels("Y")
    sport1.SportEngine("Y")
    sport1.SportInterior("N")
    sport1.display()

    print("\nSportcar 2")
    sport2.SportWheels("N")
    sport2.SportEngine("Y")
    sport2.SportInterior("Y")
    sport2.display()

    print("\nTesting all option combinations:")

    for wheels in ["N", "Y"]:
        for engine in ["N", "Y"]:
            for interior in ["N", "Y"]:
                sport1.SportWheels(wheels)
                sport1.SportEngine(engine)
                sport1.SportInterior(interior)

                print("\nWheels:", wheels,
                      "Engine:", engine,
                      "Interior:", interior)
                print("Updated price: $",
                      format(sport1.updatedPrice(), ",.2f"),
                      sep="")


main()
