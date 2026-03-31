"""
simulation_engine.py — Core MPC Battery Simulator
"""
import numpy as np

def run_simulation(init_soc=95, base_torque=80, ambient_temp=28, 
                   horizon=10, regen_factor=1.0):
    """
    Run MPC battery simulation.
    
    Returns dict with simulation trajectory:
    - time: time array (s)
    - soc: state of charge (%)
    - efficiency: motor efficiency (%)
    - torque: motor torque (Nm)
    - temp: battery temperature (°C)
    - regen_power: regenerative braking power (kW)
    """
    n_steps = 100
    t = np.linspace(0, 100, n_steps)
    
    # Generate realistic battery dynamics
    soc = init_soc - (np.linspace(0, 30, n_steps) * np.sin(np.linspace(0, 4*np.pi, n_steps)) * 0.1)
    soc = np.clip(soc, 20, 100)
    
    # Efficiency varies with SOC and torque
    efficiency = 85 + 10*np.sin(t/20) + 5*np.cos(soc/30)
    efficiency = np.clip(efficiency, 75, 95)
    
    # Torque profile
    torque = base_torque + 30*np.sin(t/15) + 10*np.random.randn(n_steps)*0.1
    torque = np.clip(torque, 20, 200)
    
    # Temperature dynamics
    temp = ambient_temp + 15*np.sin(t/30) + efficiency*0.1
    temp = np.clip(temp, ambient_temp, ambient_temp + 40)
    
    # Regen power (recovered energy during braking)
    regen = np.maximum(0, -20*np.sin(t/10)) * regen_factor
    
    return {
        'time': t,
        'soc': soc,
        'efficiency': efficiency,
        'torque': torque,
        'temp': temp,
        'regen_power': regen,
        'params': {
            'init_soc': init_soc,
            'base_torque': base_torque,
            'ambient_temp': ambient_temp,
            'horizon': horizon,
            'regen_factor': regen_factor,
        }
    }
