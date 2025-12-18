#uppgift 1
car = {
    "chevrolet" : "camaro",
    "ford" : "mustang", 
    "dodge" : "charger"
}

#uppgift 2
print(car["ford"])

#uppgift 3
cars =[
{
   
    "chevorlet" : "camaro",
    "ford" : "mustang", 
    "dodge" : "charger"
},
{
    
    "chevorlet" : "Corvette",
    "ford" : "F-150", 
    "dodge" :  "ram"
}
]

#uppgift 4,5

while True:

    for car in cars:
        print(f"chevorlet: {car['chevorlet']}")
        print(f"ford: {car['ford']}")
        print(f"doge: {car['dodge']}"+"\n")

    chevorlet = input("Ange en chevorlet modell: ")
    ford = input("Ange en ford modell: ")   
    dodge = input("Ange en dodge modell: ")

    cars.append(
            {
            "chevorlet": chevorlet,
            "ford": ford,
            "dodge": dodge
            }
    )

#uppgift 6
 
    x = input("vill du ta bort en bil grupp? (ja/nej): ")
    print(cars)

    if x == "ja":
        try:
            anwser = int(input("Ange bilgruppen du vill ta bort 0, 1, 2...: "))
            cars.pop(anwser)
        except:
            print("du behöver ange ett nummer")

    elif x == "nej":
        print("okej")
        
            
# uppgift 7 

    change = input("vill du ändra en bilgrupp? (ja/nej): ")

    if change == "ja":
        try:
            index = int(input("Ange bilgruppen du vill ändra (0, 1, 2...): "))

            print("Ange nya modeller:")
            chevorlet = input("Ny chevorlet modell: ")
            ford = input("Ny ford modell: ")
            dodge = input("Ny dodge modell: ")

            cars[index]["chevorlet"] = chevorlet
            cars[index]["ford"] = ford
            cars[index]["dodge"] = dodge


        except:
            print("du måste ange ett giltigt nummer")

    elif change == "nej":
        print("okej")