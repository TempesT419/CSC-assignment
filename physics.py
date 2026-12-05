def force(mass, acceleration):
    result=mass*acceleration
    return result
print("force:", force(10, 5), "N")
def tension(mass):
    gravity=9.8
    result=mass*gravity
    return result
print("tension:",tension(5), "N")    

def velocity(distance,time):
    result=distance/time
    return result
print("velocity:",velocity(100,20), "m/s")

    
def acceleration(final_velocity, initial_velocity, time):
    result = (final_velocity - initial_velocity) / time
    return result

print("acceleration:",acceleration(20, 5, 3), "m/s²")

    
def resistance(voltage, current):
    result = voltage / current
    return result

print("resistance:",resistance(12, 2), "ohms"")
    