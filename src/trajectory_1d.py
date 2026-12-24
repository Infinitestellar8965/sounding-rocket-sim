import ideal_rocket
import numpy as np
import matplotlib.pyplot as plt
thrust = float(input("Enter the thrust of the rocket: "))
time = float(input("Enter the time of burn: "))
mass_flow_rate = float(input("Enter the mass of fuel consumed: "))/time
t = 0.01
v = 0
velocity_plot = np.array([])
while v >= 0:
    a = thrust - (ideal_rocket.mass_initial - mass_flow_rate*t)*ideal_rocket.g0
    v = a*t
    t = t + 0.01
    time_plot = np.arange(0.01,t,0.01)
    np.append(velocity_plot,v,axis = None)

plt.title("Trajectory")
plt.plot(time_plot,velocity_plot)
plt.show()
