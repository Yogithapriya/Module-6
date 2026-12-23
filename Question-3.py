class Fish:
    def type(self):
        print("fish")

class Shark(Fish):
    def type(self):
        print('shark')
	

obj_goldfish=Fish()
obj_hammerhead=Shark()

a=(obj_goldfish,obj_hammerhead)
for i in a:
    i.type()
