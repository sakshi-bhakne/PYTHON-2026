#delegation means one class give work to another class

class printer:
    def print_document(self):
        print("document printed")
class computer:
    def __init__(self):
        self.printer = printer()
    def print_file(self):
        self.printer.print_document()
c1 = computer()
c1.print_file()