import numpy as np
import matplotlib.pyplot as plt
from controllerP import controller_proportional
from controllerPI import controller_PI
from controllerPID import controller_PID
from sys_performances import *

#systems parameters
ambient_temp = 25.0
initial_temp = 25.0
thermal_capacity = 5000.0
heat_loss_coefficient = 10.0

#sim parameters
sim_time = 1000
dt = 1.0

#perturbation
t_disturbance = 600
heat_loss_disturbed = 14.0

#initial conditions
temperature = initial_temp
temp_max = 0.0
setpoint = 80.0
time_values, temp_values, power_values = [], [], []
integral = 0.0
ki, kp, kd  = 0.5, 100, 1000.0
temperature_prev = temperature
tolerance = 0.02
low_interval, high_interval =10, 90



#adaptors
def step_P(temperature, state):
    return controller_proportional(temperature, setpoint, kp=100)
def step_PI(temperature, state):
    heater_power, state["integral"] = controller_PI( temperature, state["integral"], setpoint, kp, ki, dt)
    return heater_power
def step_PID(temperature, state):
    heater_power, state["integral"], state["temperature_prev"] = controller_PID(
        temperature,
        state["temperature_prev"],
        state["integral"],
        setpoint=setpoint,
        kp=kp,
        kd=kd,
        ki=ki,
        dt=dt,
    )
    return heater_power


# Simulation loop
def simulate(controller_step):

    #Edge Cases
    if dt <= 0:
        raise ValueError("dt must be positive")

    if sim_time <= 0:
        raise ValueError("sim_time must be positive")

    if thermal_capacity <= 0:
        raise ValueError("thermal_capacity must be positive")
    
    temperature = initial_temp
    K = heat_loss_coefficient
    state = {"integral": 0.0,"temperature_prev":temperature}
    time_values , temp_values , power_values = [], [], []

    for t in np.arange(0, sim_time, dt):

        # Perturbations
        if t >= t_disturbance:
           K = heat_loss_disturbed

        # Heater Power PID
        heater_power = controller_step(temperature, state)
        power_values.append(heater_power)

        # Thermal model
        temperature_change = (heater_power - heat_loss_coefficient * (temperature - ambient_temp)) / thermal_capacity

        # Numerical integration
        temperature += temperature_change*dt
        time_values.append(t)   
        temp_values.append(temperature)
    return np.array(time_values), np.array(temp_values), np.array(power_values)

def compute_metrics(time_values, temp_values):
    idx = int(t_disturbance / dt)
    t1, T1 = time_values[:idx], temp_values[:idx]
    t2, T2 = time_values[idx:], temp_values[idx:]
    recovery = Settling_time(t2, T2, setpoint, initial_temp, tolerance)
    if recovery is not None:
        recovery -= t_disturbance 
    return {
        "Rise time": Rise_time(T1, t1, initial_temp, low_interval, high_interval, setpoint),
        "Settling time": Settling_time(t1, T1, setpoint, initial_temp, tolerance),
        "Overshoot %": Overshoot(np.max(T1), initial_temp, setpoint),
        "SS error (inainte)": steady_state_error(setpoint, T1[-1]),
        "Abatere max (dupa)": max(0.0, setpoint - np.min(T2)),
        "Timp recuperare": recovery,
        "SS error (final)": steady_state_error(setpoint, T2[-1]),
    }
def fmt(x):
    return "N/A" if x is None else f"{x:.2f}"

# --- comparatie ---
controllers = {"P": step_P, "PI": step_PI, "PID": step_PID}
results, curves = {}, {}

for name, step in controllers.items():
    t, T, P = simulate(step)
    results[name] = compute_metrics(t, T)
    curves[name] = (t, T)

# tabel
names = list(controllers)
print(f"{'Indicator':<22}" + "".join(f"{n:>10}" for n in names))
print("-" * (22 + 10 * len(names)))
for metric in results[names[0]]:
    print(f"{metric:<22}" + "".join(f"{fmt(results[n][metric]):>10}" for n in names))

# grafic comparativ
for name, (t, T) in curves.items():
    plt.plot(t, T, label=name)
plt.axhline(setpoint, linestyle=    "--", color="k", label=f"Setpoint ({setpoint}°C)")
plt.xlabel("Time (seconds)"); plt.ylabel("Temperature (°C)")
plt.title("Comparatie P / PI / PID"); plt.legend(); plt.grid(); plt.show()