import numpy as np

def controller_PI(
        temperature,
        integral, 
        setpoint= 80.0, 
        kp = 100.0,
        ki = 0.0,
        dt = 1.0,
        max_power = 2000.0
):
    error=setpoint-temperature
    Proportional = kp * error
    integral_new = np.clip(integral + ki * error * dt, 0, max_power)
    PI = Proportional + integral_new
    PI = np.clip(PI, 0 , max_power)
    return PI, integral_new