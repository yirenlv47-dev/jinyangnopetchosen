from src.adopter import Adopter
from src.center import AdoptionCenter
from src.factory import PetFactory


def build_demo_center():
    factory = PetFactory()
    center = AdoptionCenter("Happy Paws Pet Adoption Center")

    pets = [
        factory.create_pet("dog", "豆豆", 8, "金毛"),
        factory.create_pet("dog", "可乐", 18, "柯基"),
        factory.create_pet("cat", "奶茶", 6, "英短"),
        factory.create_pet("cat", "雪球", 20, "布偶"),
        factory.create_pet("rabbit", "团团", 0.5, "垂耳兔"),
        factory.create_pet("hamster", "芝麻", 2, "三线仓鼠"),
    ]

    for pet in pets:
        center.add_pet(pet)

    return center


def main():
    center = build_demo_center()
    adopter = Adopter("张三", "13800000000")

    print("=== 全部待领养宠物 ===")
    center.show_available_pets()

    print("\n=== 筛选：大型宠物 + 幼年 ===")
    young_large_pets = center.filter_pets(size_group="大型", age_group="幼年")
    for pet in young_large_pets:
        print(pet.show_info())

    print("\n=== 办理领养 ===")
    center.adopt_pet(adopter, "豆豆")

    print("\n=== 领养人信息 ===")
    print(adopter.show_info())

    print("\n=== 剩余待领养宠物 ===")
    center.show_available_pets()


if __name__ == "__main__":
    main()
