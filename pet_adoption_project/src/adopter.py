class Adopter:
    def __init__(self, name, phone):
        self.name = name
        self.phone = phone
        self.adopted_pets = []

    def adopt(self, pet):
        self.adopted_pets.append(pet)

    def show_info(self):
        if not self.adopted_pets:
            return f"{self.name} 暂未领养宠物"

        pet_names = [pet.name for pet in self.adopted_pets]
        return f"{self.name} 已领养: {', '.join(pet_names)}"
