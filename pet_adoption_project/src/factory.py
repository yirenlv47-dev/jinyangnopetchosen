from src.pet import Cat, Dog, Hamster, Rabbit


class PetFactory:
    def create_pet(self, pet_type, name, age_months, breed):
        pet_type = pet_type.lower()

        if pet_type == "dog":
            self._check_breed(breed, Dog.COMMON_BREEDS)
            return Dog(name, age_months, breed)

        if pet_type == "cat":
            self._check_breed(breed, Cat.COMMON_BREEDS)
            return Cat(name, age_months, breed)

        if pet_type == "rabbit":
            self._check_breed(breed, Rabbit.COMMON_BREEDS)
            return Rabbit(name, age_months, breed)

        if pet_type == "hamster":
            self._check_breed(breed, Hamster.COMMON_BREEDS)
            return Hamster(name, age_months, breed)

        raise ValueError(f"不支持的宠物类型: {pet_type}")

    def _check_breed(self, breed, allowed_breeds):
        if breed not in allowed_breeds:
            raise ValueError(f"不支持的品种: {breed}，可选品种: {allowed_breeds}")
