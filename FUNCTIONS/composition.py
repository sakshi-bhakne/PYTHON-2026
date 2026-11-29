#Composition refers to when one class contains an objecct of an another class.

class engine:
    def start(self):
        print("engine started")
class car:
    def __init__(self):
        self.engine = engine()
    def start_car(self):
        self.engine.start()
        print("car started")
c1 = car()
c1.start_car()