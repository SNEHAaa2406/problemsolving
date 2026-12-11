class parent:
    def display(self):
        print("hiii")
class child(parent):
    def show(self):
        print("propery inherited")
obj=child()
obj.show()
obj.display()
