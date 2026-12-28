import math
import matplotlib.pyplot as plaat #metplotlib is a very big liberary show that as par as our need whe use pyplot.
print("satyam gaur")

x = []
y = []

for i in range(-100, 100):
    y.append(math.sin(i*0.1)) #0.1 isliye kiya taki curve smooth bane.
    x.append(i)

print(x)
print(y)

plaat.plot(x,y)
plaat.grid()
plaat.show()
