class Car:
    def __init__(self, number):
        self.number = number


class Parking:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cars = []

    def park(self, car):
        if len(self.cars) < self.capacity:
            self.cars.append(car)

    def leave(self, car):
        self.cars.remove(car)


#2

class User:
    def __init__(self, name):
        self.name = name

    def send(self, message, room):
        room.broadcast(self, message)


class ChatRoom:
    def __init__(self):
        self.users = []

    def join(self, user):
        self.users.append(user)

    def broadcast(self, sender, message):
        for u in self.users:
            print(f"{sender.name}: {message}")
