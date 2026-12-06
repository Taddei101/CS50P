class Food:
    base_hearts = 1

    def __init__(self, ingredients):
        self.ingredients =  ingredients
        self.hearts = Food.calculate_hearts(ingredients)

    @classmethod
    def calculate_hearts(cls, ingredients):
        hearts = cls.base_hearts
        for ingredient in ingredients:
            hearts += 1
        return hearts

    @classmethod
    def from_nothing(cls, hearts):
        food = cls(ingredients=[])
        food.hearts = hearts
        return food

def main():
    mushroom_skewer =  Food.from_nothing(hearts=2)

    dracena_cakes = Food(ingredients=["Dracena", "Litops", "Lora Leaf"])

    print(f" Food heals {mushroom_skewer.hearts} hearts")


main()