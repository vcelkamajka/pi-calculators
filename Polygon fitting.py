import pandas as pd
import matplotlib.pyplot as plt
import math
import numpy as np
import matplotlib.animation as animation

# get pi through approximation of circle through polygons.
# area of a triangle inscribed in circle = 1/2 * r^2 * sin(360/n) * n , where n is the no. of sides.

def pi_approx_func(n, r):
    area = (1/2) * (r**2) * np.sin(np.radians(360/n)) * n
    return(area)

approx_list = []
no_sides_list = []
pi_list = []

n = input('How many sides would you like?: ')

for n in range(2, int(n)):
    #pi_approx_func(n, 1)
    #delta = math.pi - pi_approx_func(n, 1)
    #approx_list.append(delta)
    approx_list.append(pi_approx_func(n,1))
    no_sides_list.append(n)
    pi_list.append(math.pi)

fig, ax = plt.subplots()

if n > 100:
    ax.set_xscale('log', base=10) # log base 10 scale
else:
    pass

plot = plt.plot(no_sides_list[0], approx_list[0])[0]
plt.plot(no_sides_list, pi_list)
plt.xlabel('No. of sides')
plt.ylabel('Area of Circle')
plt.legend(['Pi Approx.', 'Pi'])

# 99.99% of pi and above shaded green
high_pi = np.full_like(no_sides_list,0.9999 * np.pi, dtype=float) # dtype specifies number, default is int

ax.fill_between(no_sides_list, approx_list, where= approx_list > high_pi   ,facecolor='green', alpha=0.2)

def update(frame): # animation
    x = no_sides_list[:frame]
    y = approx_list[:frame]
    data = np.stack([x, y]).T
    plot.set_xdata(no_sides_list[:frame])
    plot.set_ydata(approx_list[:frame])
    return(plot)


ani = animation.FuncAnimation(fig=fig, func=update, frames=60, interval=10)
plt.show()

