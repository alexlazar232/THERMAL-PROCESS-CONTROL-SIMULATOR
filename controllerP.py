import numpy as np

def controller_proportional( 
        temperature, 
        setpoint:float = 80.0, 
        kp:float = 70.0,
        max_power = 2000.0
):
    error=setpoint-temperature
    Proportional = kp * error
    Proportional = np.clip(Proportional, 0 , max_power)
    return Proportional