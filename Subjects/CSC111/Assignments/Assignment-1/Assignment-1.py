power =float(input("power ="))
time =float(input("time ="))
capacity =float(input("capacity ="))
energy = power* time
percent = energy / capacity *100
print("energy:",energy)
print("percent:",percent)