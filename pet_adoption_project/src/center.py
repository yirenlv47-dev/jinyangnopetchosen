class AdoptionCenter:
    def __init__(self, name):
        self.name = name
        self.pets = []

    def add_pet(self, pet):
        self.pets.append(pet)

    def show_available_pets(self):
        if not self.pets:
            print("当前没有待领养宠物")
            return

        for pet in self.pets:
            print(pet.show_info())

    def filter_pets(self, size_group=None, breed=None, age_group=None):
        result = []
        for pet in self.pets:
            if size_group is not None and pet.size_group != size_group:
                continue
            if breed is not None and pet.breed != breed:
                continue
            if age_group is not None and pet.get_age_group() != age_group:
                continue
            result.append(pet)
        return result

    def adopt_pet(self, adopter, pet_name):
        for pet in self.pets:
            if pet.name == pet_name:
                adopter.adopt(pet)
                self.pets.remove(pet)
                print(f"{adopter.name} 成功领养了 {pet.name}")
                return pet

        print(f"没有找到名为 {pet_name} 的待领养宠物")
        return None
