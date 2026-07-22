# 宠物领养系统

这是一个用于小学期 Python 面向对象大作业的示例项目。

项目主题是“宠物领养系统”，主要展示：

- 至少 4 个类的实现
- 类之间的继承关系
- 工厂模式创建不同宠物对象
- `main.py` 调用 `src/` 文件夹下的类和函数

## 运行方式

在项目根目录执行：

```bash
python main.py
```

## 项目结构

```text
pet_adoption_project/
├── main.py
├── src/
│   ├── __init__.py
│   ├── pet.py
│   ├── factory.py
│   ├── adopter.py
│   └── center.py
└── README.md
```

## 类设计

- `Pet`：宠物父类
- `LargePet`：大型宠物，继承 `Pet`
- `SmallPet`：小型宠物，继承 `Pet`
- `Dog`：狗，继承 `LargePet`
- `Cat`：猫，继承 `LargePet`
- `Rabbit`：兔子，继承 `SmallPet`
- `Hamster`：仓鼠，继承 `SmallPet`
- `PetFactory`：宠物工厂，负责创建不同类型宠物
- `Adopter`：领养人
- `AdoptionCenter`：领养中心，负责添加、筛选和领养宠物

## 分类规则

- 猫狗属于大型宠物，1 年以内为幼年，即 `age_months < 12`
- 兔子和仓鼠属于小型宠物，1 个月以内为幼年，即 `age_months < 1`
- 猫狗各设置 4 种常见品种
- 兔子和仓鼠各设置 2 种常见品种
