from collections import namedtuple
color=(55,155,255)

print(color[0])
print(color[1])
print(color[2])

colordict={
    "red":55,
    "green":155,
    "blue":255
}
print("Dictionary : ")
print(colordict["red"])

print("named Tuple")
Colornamedtup=namedtuple('Colornamedtup',['red','green','blue'])

color=Colornamedtup(55,45,123)
print(color.red)
