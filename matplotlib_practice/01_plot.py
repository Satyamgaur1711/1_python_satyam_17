import math
import matplotlib.pyplot as plaat #metplotlib is a very big liberary show that as par as our need whe use pyplot.
x = []
y = []

for i in range(-100, 100):
    y.append(math.sin(i*0.1)) #0.1 isliye kiya taki curve smooth bane. number of points ko badhanye ke liye.
    x.append(i*0.1)
plaat.plot(x,y)
plaat.grid()
plaat.show()

student = ["a", "b", "c", "d"]
marks = [10,20,30,40]



plaat.bar(student, marks) # is tarah ham bar graph print kar sakty hai. 
plaat.show()

branch = ["CSE", "AIML", "AIDS", "ECE", "IT"]
placed_student = [40, 75, 20, 50, 65]

plaat.pie(placed_student, labels=branch)
plaat.title("placement rate of all branches")
plaat.show()