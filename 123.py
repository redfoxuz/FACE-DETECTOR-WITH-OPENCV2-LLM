import os

file_path = 'C:/Users/admin/PyCharmMiscProject/images/aaa.jpg'  # Fayl manzilingizni tekshiring
if os.path.exists(file_path):
    print("Fayl mavjud")
else:
    print("Fayl topilmadi!")
