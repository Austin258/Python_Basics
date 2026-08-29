places = ("Lagos", "Abuja", "Kano", "Kaduna", "Port Harcourt", "Ibadan", "Enugu", "Benin City", "Jos")

print(places.index("Kaduna"))

print(places.count("Lagos"))

print(places[2:5])

print(places[:3])

print(places[3:6])

print(places[6:])

# # del places

print(places.__len__())

print(len(places))

print(sorted(places))

print(places.__contains__("Ibadan"))

print(places.__getitem__(3))

print(places.__str__())

print(reversed(places))

print("Enugu" in places)

print(places*2)

print("Enugu" not in places)

print("Jos" == places[6])

print("Lagos" != places[6])