class Player:
    def __init__(self):
        self.name = "NA"
        self.shirt_no = 0
        self.position = 1

    def read_player(self):
        self.name = input("Enter Player Name: ")
        self.shirt_no = int(input("Enter Shirt Number: "))
        self.position = int(input("Enter Position (1 Goalkeeper, 2 Defender, 3 Middle, 4 attacker): "))
        while self.position < 1 or self.position > 4:
            self.position = int(input("Enter Position (1 Goalkeeper, 2 Defender, 3 Middle, 4 attacker): "))

    def player_info(self):
        if self.position == 1:
            pos = "Goalkeeper"
        elif self.position == 2:
            pos = "Defender"
        elif self.position == 3:
            pos = "Middle"
        else:
            pos = "Attacker"
        return self.name + " | " + str(self.shirt_no) + " | " + pos


players = [Player(), Player(), Player()]

for p in players:
    p.read_player()
    print(p.player_info())
    print()