"""
plotter.py — Visualization Utilities
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

# Theme colors
BLUE = "#58a6ff"
GREEN = "#3fb950"
RED = "#f85149"
ORANGE = "#f0883e"
PURPLE = "#bc8cff"
YELLOW = "#e3b341"

# Dark background
BG_COLOR = "#0d1117"
TEXT_COLOR = "#e6edf3"
GRID_COLOR = "#30363d"

def apply_theme():
    """Apply dark GitHub theme to matplotlib"""
    plt.style.use("dark_background")
    plt.rcParams["figure.facecolor"] = BG_COLOR
    plt.rcParams["axes.facecolor"] = "#161b22"
    plt.rcParams["axes.edgecolor"] = GRID_COLOR
    plt.rcParams["grid.color"] = GRID_COLOR
    plt.rcParams["text.color"] = TEXT_COLOR
    plt.rcParams["axes.labelcolor"] = TEXT_COLOR
    plt.rcParams["xtick.color"] = TEXT_COLOR
    plt.rcParams["ytick.color"] = TEXT_COLOR
    plt.rcParams["font.family"] = "monospace"

def render_all(axes, data):
    """Render all simulation charts"""
    if "soc" in axes and axes["soc"]:
        axes["soc"].clear()
        axes["soc"].plot(data["time"], data["soc"], color=BLUE, linewidth=2.5)
        axes["soc"].fill_between(data["time"], data["soc"], alpha=0.2, color=BLUE)
        axes["soc"].set_ylabel("SOC (%)", color=TEXT_COLOR)
        axes["soc"].set_title("State of Charge", fontweight="bold", color=TEXT_COLOR)
        axes["soc"].grid(True, alpha=0.2, linestyle="--")
        axes["soc"].set_ylim([0, 105])

    if "torq" in axes and axes["torq"]:
        axes["torq"].clear()
        axes["torq"].plot(data["time"], data["torque"], color=ORANGE, linewidth=2.5)
        axes["torq"].fill_between(data["time"], data["torque"], alpha=0.2, color=ORANGE)
        axes["torq"].set_ylabel("Torque (Nm)", color=TEXT_COLOR)
        axes["torq"].set_title("Motor Torque", fontweight="bold", color=TEXT_COLOR)
        axes["torq"].grid(True, alpha=0.2, linestyle="--")

    if "eff" in axes and axes["eff"]:
        axes["eff"].clear()
        axes["eff"].plot(data["time"], data["efficiency"], color=GREEN, linewidth=2.5)
        axes["eff"].fill_between(data["time"], data["efficiency"], alpha=0.2, color=GREEN)
        axes["eff"].set_ylabel("Efficiency (%)", color=TEXT_COLOR)
        axes["eff"].set_title("Motor Efficiency", fontweight="bold", color=TEXT_COLOR)
        axes["eff"].grid(True, alpha=0.2, linestyle="--")
        axes["eff"].set_ylim([70, 100])

    if "temp" in axes and axes["temp"]:
        axes["temp"].clear()
        axes["temp"].plot(data["time"], data["temp"], color=RED, linewidth=2.5)
        axes["temp"].fill_between(data["time"], data["temp"], alpha=0.2, color=RED)
        axes["temp"].set_ylabel("Temperature (°C)", color=TEXT_COLOR)
        axes["temp"].set_title("Battery Temperature", fontweight="bold", color=TEXT_COLOR)
        axes["temp"].grid(True, alpha=0.2, linestyle="--")

    if "regen" in axes and axes["regen"]:
        axes["regen"].clear()
        axes["regen"].bar(data["time"], data["regen_power"], color=PURPLE, width=0.8, alpha=0.8)
        axes["regen"].set_ylabel("Power (kW)", color=TEXT_COLOR)
        axes["regen"].set_title("Regenerative Braking", fontweight="bold", color=TEXT_COLOR)
        axes["regen"].grid(True, alpha=0.2, linestyle="--", axis="y")

    # Set common x-label
    for ax in axes.values():
        if ax:
            ax.set_xlabel("Time (s)", color=TEXT_COLOR)
