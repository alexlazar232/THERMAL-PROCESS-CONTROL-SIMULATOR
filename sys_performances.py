import numpy as np

def Overshoot(
        temp_max,
        t_initial = 25,
        t_setpoint = 80
):
    if (t_setpoint - t_initial ) == 0:
        return None
    overshoot = max(0.0,((temp_max - t_setpoint) / (t_setpoint - t_initial)) * 100)
    return overshoot

def Settling_time(
        time_values,
        temp_values,
        setpoint=80,
        initial_temp=25.0,
        tolerance = 0.02, # 2%
):
    delta_t = tolerance  * ( setpoint - initial_temp)
    inferion_lim = setpoint - delta_t
    superior_lim = setpoint + delta_t
    for i in range(len(temp_values)):
        if np.all((temp_values[i:] >= inferion_lim ) & (temp_values[i:] <= superior_lim)):
                return time_values[i]
    return None
        
        
def Rise_time(
          temp_values,
          time_values,
          temp_initial,
          low_interval,
          high_interval,
          setpoint
):
     delta_t = setpoint - temp_initial
     tr_low = temp_initial + (low_interval/100) * delta_t
     tr_high = temp_initial + (high_interval/100) * delta_t
     indices_low = np.where( temp_values >= tr_low)[0]
     indices_high = np.where(temp_values >= tr_high)[0]
     if indices_low.size == 0 or indices_high.size == 0:
        return None
     return time_values[indices_high[0]] - time_values[indices_low[0]]

def steady_state_error( setpoint, final_temp):
     return setpoint - final_temp