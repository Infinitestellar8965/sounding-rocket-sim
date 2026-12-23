import math
import matplotlib.pyplot as plt
import numpy as np

g0 = 9.80665 # Acceleration due to garvity at the surafce of the earth

def del_v(mass_i, mass_f,Isp):
    '''
    mass_i = Initial velocity of the rocket
    mass_f = Final velocity of the rocket
    v_fuel = exit velocity of the fuel
    Isp = Specific impulse of the engine
    '''
    if mass_f > mass_i:
        raise ValueError("The final mass should be less than the initial mass")
    # by using ideal rocket equation
    delta_v = (Isp*g0)*math.log(mass_i/mass_f)
    return delta_v

mass_initial = float(input("Enter the initial mass of the rocket: "))
mass_final = float(input("Enter the final mass of the rocket: "))
isp = float(input("Enter the ISP of engine: "))

delta_v = del_v(mass_initial, mass_final, isp)

print("Exhaust velocity of fuel:",isp * g0,"m/s")

print("The ideal delta v of the rocket is:",delta_v,"m/s")


'''
Plotting the mass ratio vs delta v
'''


massr_start = float(input("Enter the starting value of the mass ratio(mi/mf): "))
massr_finish = float(input("Enter the ending value of mass ratio(mi/mf): "))

mass_ratio_array = np.linspace(massr_start,massr_finish, 100)

delta_v_array = isp*g0*np.log(mass_ratio_array)

plt.plot(mass_ratio_array, delta_v_array)

plt.title("Mass ratio(mi/mf) vs Delta v")
plt.xlabel("Mass ratio(mi/mf)")
plt.ylabel("Delta V")

plt.show()