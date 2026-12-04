import numpy as np

def controller_PID(
        temperature,
        temperature_prev,
        integral, 
        setpoint= 80.0, 
        kp = 100.0,
        kd=0.0,
        ki = 0.0,
        dt = 1.0,
        max_power = 2000.0
):
    error=setpoint-temperature
    Proportional = kp * error
    integral_new = np.clip( integral + ki* error * dt , 0 , max_power )
    derivative = - kd * (temperature - temperature_prev)/dt
    PID = Proportional + integral_new + derivative
    PID = np.clip(PID, 0 , max_power)
    return PID, integral_new, temperature