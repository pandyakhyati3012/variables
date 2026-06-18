print("welcome to the Interractive personal data collector!?\n")


name = input("please enter your name")
age =int(input("please enter your age"))
height = float(input("please enter your height in meters:"))
fav_number = int(input("please enter your favourite number:"))


print("\nThank you! Here is the information we collected:\n")


current_year = 2023
birth_year = current_year - age



print(f"Name:{name} (Type :{type(name)},memory address : {id (name)})")
print(f"Age :{age} ( Type :{type( age )},memory address :{id (age )})")
print(f"Height :{height} (Type :{type(height)},memory address :{id (height)})")
print (f"Favourite number :{ fav_number }(type:{(fav_number)},memory address:{id ( fav_number)}")


print(f"\nyour birth year is approximately:{birth_year} ( based on your age of {age})")


print("\nThankyou for using the personal datacollecter . Goodbye !")
