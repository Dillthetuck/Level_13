#inheritance practice

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def display_info(self):
        return f"Product Name: {self.name}, Price: ${self.price:.2f}"

    def apply_discount(self, discount_percentage):
        discount_amount = self.price * (discount_percentage / 100)
        self.price -= discount_amount
        return f"Discount applied. New Price: ${self.price:.2f}"


class Book(Product):
    def __init__(self, name, price, author):
        super().__init__(name, price)
        self.author = author

    def display_info(self):
        base_info = super().display_info()
        return f"{base_info}, Author: {self.author}"

class VideoGame(Product):
    def __init__(self, name, price, platform):
        super().__init__(name, price)
        self.platform = platform

    def display_info(self):
        base_info = super().display_info()
        return f"{base_info}, Platform: {self.platform}"


class Enemy:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

        shiny = False

    def display_info(self):
        return f"Enemy Name: {self.name}, Health: {self.health}, Attack Power: {self.attack_power}"
    

class Skeleton(Enemy):
    def __init__(self, name, health, attack_power, biome, weapon_type):
        super().__init__(name, health, attack_power)
        self.biome = biome
        self.weapon_type = weapon_type
        Enemy.shiny = True

    def display_info(self):
        base_info = super().display_info()
        return f"{base_info}, Biome: {self.biome}, Weapon Type: {self.weapon_type}"



if __name__ == "__main__":
    cave_skeleton = Skeleton("Snowbone", 100, 15, "tundra", "bow")
    print(cave_skeleton.display_info())

    Stardew_Valley = VideoGame("Stardew Valley", 14.99, "PC")
    print(Stardew_Valley.display_info())
    