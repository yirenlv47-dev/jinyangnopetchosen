from dataclasses import dataclass


@dataclass
class Pet:
    name: str
    age_months: float
    breed: str
    size_group: str

    def get_age_group(self):
        return "未分类"

    def make_sound(self):
        return "..."

    def show_info(self):
        return (
            f"{self.name} | {self.__class__.__name__} | "
            f"{self.size_group} | {self.breed} | "
            f"{self.age_months}个月 | {self.get_age_group()} | "
            f"叫声: {self.make_sound()}"
        )


class LargePet(Pet):
    def __init__(self, name, age_months, breed):
        super().__init__(name, age_months, breed, "大型")

    def get_age_group(self):
        if self.age_months < 12:
            return "幼年"
        return "成年"


class SmallPet(Pet):
    def __init__(self, name, age_months, breed):
        super().__init__(name, age_months, breed, "小型")

    def get_age_group(self):
        if self.age_months < 1:
            return "幼年"
        return "成年"


class Dog(LargePet):
    COMMON_BREEDS = ["金毛", "柯基", "泰迪", "拉布拉多"]

    def make_sound(self):
        return "汪汪"


class Cat(LargePet):
    COMMON_BREEDS = ["英短", "美短", "布偶", "橘猫"]

    def make_sound(self):
        return "喵喵"


class Rabbit(SmallPet):
    COMMON_BREEDS = ["垂耳兔", "侏儒兔"]

    def make_sound(self):
        return "安静"


class Hamster(SmallPet):
    COMMON_BREEDS = ["金丝熊", "三线仓鼠"]

    def make_sound(self):
        return "吱吱"
