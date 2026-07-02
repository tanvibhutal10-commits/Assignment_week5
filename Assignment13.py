class College:
    college_name = "Gargoti College"

    @classmethod
    def change_college(cls, new_name):
        cls.college_name = new_name

    @classmethod
    def display(cls):
        print("College Name:", cls.college_name)


College.display()

College.change_college("KHC College")

College.display()