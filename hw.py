class Grandparent:
    def __init__(self, age):
        self.age = age

    def info(self):
        return f"Мені {self.age} років."


class Parent(Grandparent):
    def __init__(self, age, height):
        super().__init__(age)
        self.height = height

    def info(self):
        return f"Мені {self.age} років, мій зріст {self.height} см."


class Child(Parent):
    def __init__(self, grandparent_age, parent_age, parent_height, child_age, child_height, hobby):
        self.grandparent = Grandparent(grandparent_age)
        self.parent = Parent(parent_age, parent_height)
        self.age = child_age
        self.height = child_height
        self.hobby = hobby

    def info(self):
        print(self.grandparent.info())
        print(self.parent.info())
        print(f"Мені {self.age} років, мій зріст {self.height} см, моє хобі — {self.hobby}.")


child1 = Child(70, 45, 175, 12, 150, "малювання")
child1.info()