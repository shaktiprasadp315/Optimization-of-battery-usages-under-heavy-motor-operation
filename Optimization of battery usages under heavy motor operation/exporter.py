"""
exporter.py — Data Export Utilities
"""
import os
import csv
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from .plotter import apply_theme, render_all, BLUE, GREEN, RED, ORANGE, PURPLE, YELLOW
from .plotter import BG_COLOR, TEXT_COLOR, GRID_COLOR

OUTPUT_DIR = "./output"

def _ensure_output_dir():
    """Ensure output directory exists"""
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

def export_csv(data, kpis):
    """Export simulation trajectory to CSV"""
    _ensure_output_dir()
    
    filepath = os.path.join(OUTPUT_DIR, "simulation_data.csv")
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Time(s)', 'SOC(%)', 'Efficiency(%)', 'Torque(Nm)', 
                        'Temperature(C)', 'RegenPower(kW)'])
        
        for i in range(len(data['time'])):
            writer.writerow([
                f"{data['time'][i]:.2f}",
                f"{data['soc'][i]:.2f}",
                f"{data['efficiency'][i]:.2f}",
                f"{data['torque'][i]:.2f}",
                f"{data['temp'][i]:.2f}",
                f"{data['regen_power'][i]:.4f}",
            ])
    
    print(f"  ✓ Exported: {filepath}")

def export_kpi_csv(kpis):
    """Export KPIs to CSV"""
    _ensure_output_dir()
    
    filepath = os.path.join(OUTPUT_DIR, "kpis.csv")
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Metric', 'Value'])
        writer.writerow(['MPC Efficiency (%)', f"{kpis['eff']:.2f}"])
        writer.writerow(['Naive Efficiency (%)', f"{kpis['naive']:.2f}"])
        writer.writerow(['Efficiency Gain (%)', f"{kpis['gain']:.2f}"])
        writer.writerow(['SOC Preserved (%)', f"{kpis['saved']:.2f}"])
        writer.writerow(['Regen Energy (kWh)', f"{kpis['regen']:.4f}"])
        writer.writerow(['Peak Torque (Nm)', f"{kpis['peak']:.2f}"])
    
    print(f"  ✓ Exported: {filepath}")

def export_report_png(data, kpis, params):
    """Export comprehensive report as PNG"""
    _ensure_output_dir()
    
    apply_theme()
    
    fig = plt.figure(figsize=(18, 12))
    fig.patch.set_facecolor(BG_COLOR)
    fig.suptitle(
        "EV Battery MPC Optimization Report",
        fontsize=18, fontweight="bold", color=TEXT_COLOR, y=0.98
    )
    
    # Charts grid
    gs = gridspec.GridSpec(3, 3, figure=fig,
                           top=0.92, bottom=0.08,
                           hspace=0.4, wspace=0.35)
    
    axes = {
        "soc":   fig.add_subplot(gs[0, 0:2]),
        "torq":  fig.add_subplot(gs[0, 2]),
        "eff":   fig.add_subplot(gs[1, 0]),
        "temp":  fig.add_subplot(gs[1, 1]),
        "regen": fig.add_subplot(gs[1, 2]),
        "phase": fig.add_subplot(gs[2, :]),
    }
    
    # Render main charts
    render_all(axes, data)
    
    # Phase portrait: Efficiency vs SOC
    if "phase" in axes and axes["phase"]:
        axes["phase"].clear()
        scatter = axes["phase"].scatter(data["soc"], data["efficiency"], 
                                       c=data["torque"], cmap="cool", s=50, alpha=0.7)
        axes["phase"].set_xlabel("SOC (%)", color=TEXT_COLOR)
        axes["phase"].set_ylabel("Efficiency (%)", color=TEXT_COLOR)
        axes["phase"].set_title("Efficiency vs State of Charge (colored by Torque)", 
                               fontweight="bold", color=TEXT_COLOR)
        axes["phase"].grid(True, alpha=0.2, linestyle="--")
        cbar = plt.colorbar(scatter, ax=axes["phase"])
        cbar.set_label("Torque (Nm)", color=TEXT_COLOR)
    
    # Add text box with KPIs and parameters
    textstr = f"""
PARAMETERS:
  Init SOC: {params['init_soc']:.1f}%
  Base Torque: {params['base_torque']:.1f} Nm
  Ambient Temp: {params['ambient_temp']:.1f}°C
  Horizon: {params['horizon']} steps
  Regen Factor: {params['regen_factor']:.1f}

KEY METRICS:
  MPC Efficiency: {kpis['eff']:.2f}%
  Naive Efficiency: {kpis['naive']:.2f}%
  Efficiency Gain: {kpis['gain']:.2f}%
  SOC Preserved: {kpis['saved']:.2f}%
  Regen Energy: {kpis['regen']:.4f} kWh
  Peak Torque: {kpis['peak']:.2f} Nm
"""
    
    fig.text(0.02, 0.02, textstr, fontsize=9, 
            verticalalignment='bottom', fontfamily='monospace',
            bbox=dict(boxstyle='round', facecolor='#161b22', alpha=0.8, 
                     edgecolor=GRID_COLOR, linewidth=1),
            color=TEXT_COLOR)
    
    filepath = os.path.join(OUTPUT_DIR, "report.png")
    plt.savefig(filepath, dpi=150, facecolor=BG_COLOR, edgecolor='none')
    plt.close()
    
    print(f"  ✓ Exported: {filepath}")
