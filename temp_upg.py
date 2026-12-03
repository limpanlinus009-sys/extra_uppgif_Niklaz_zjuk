def check_temprature(temprature):
    if temprature < 18:
        return "För kallt"

    elif temprature <= 25:
        return "Normal temprature"

    else:
        return "För varmt"

tempra = float(input("Ange temp: "))
print(check_temprature(tempra))
