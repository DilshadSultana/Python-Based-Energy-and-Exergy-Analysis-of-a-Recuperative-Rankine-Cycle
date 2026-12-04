"""Python calculation transcribed from the submitted Python Lab Report.

The equations and assumptions are retained from the report. This is a
faithful transcription, not an independently corrected thermodynamic model.
"""

from CoolProp.CoolProp import PropsSI
import math

# -------------------------
# Given data (from problem)
# -------------------------
m_dot = 1.2                 # kg/s
P_boiler = 8e6              # Pa (8 MPa)
P_condenser = 10e3          # Pa (10 kPa)
T3 = 480.0 + 273.15         # K (turbine inlet)
T1 = 40.0 + 273.15          # K (condenser outlet)
eta_turbine = 0.85
eta_pump = 0.85
recup_eff = 0.75
T0 = 298.15                 # K, ambient for exergy calculation

# Helper wrappers (CoolProp returns SI in J/kg and J/kg/K)
def h_P_T(P, T):
    return PropsSI("H", "P", P, "T", T, "Water")  # J/kg


def s_P_T(P, T):
    return PropsSI("S", "P", P, "T", T, "Water")  # J/kg/K


def h_P_Q(P, Q):
    return PropsSI("H", "P", P, "Q", Q, "Water")


def s_P_Q(P, Q):
    return PropsSI("S", "P", P, "Q", Q, "Water")


def try_quality(P, T):
    """Return quality when available; otherwise return None."""
    try:
        return PropsSI("Q", "P", P, "T", T, "Water")
    except Exception:
        return None


def kJ(val):
    return val / 1000.0  # J/kg -> kJ/kg or W -> kW


def kjperkgK(val):
    return val / 1000.0  # J/kgK -> kJ/kgK


# -------------------------
# STATE 1 - condenser outlet (liquid to pump)
# -------------------------
P1 = P_condenser
T_1 = T1
h1 = h_P_T(P1, T_1)          # J/kg
s1 = s_P_T(P1, T_1)          # J/kg/K
x1 = try_quality(P1, T_1)    # None if single phase

# -------------------------
# PROCESS 1 -> 2 (pump)
# -------------------------
# Approximate liquid specific volume at state 1:
rho1 = PropsSI("D", "P", P1, "T", T_1, "Water")  # kg/m3
v1 = 1.0 / rho1
w_p_ideal_spec = v1 * (P_boiler - P1)               # J/kg
w_p_actual_spec = w_p_ideal_spec / eta_pump         # J/kg

h2 = h1 + w_p_actual_spec                           # J/kg
P2 = P_boiler
# Compute T2 and s2 from P2, h2
T2 = PropsSI("T", "P", P2, "H", h2, "Water")
s2 = s_P_T(P2, T2)

# -------------------------
# STATE 3 - turbine inlet
# -------------------------
P3 = P_boiler
T_3 = T3
h3 = h_P_T(P3, T_3)
s3 = s_P_T(P3, T_3)

# -------------------------
# PROCESS 3 -> 4 (turbine)
# -------------------------
P4 = P_condenser
# Isentropic enthalpy at P4 with s = s3
h4s = PropsSI("H", "P", P4, "S", s3, "Water")  # J/kg
w_turb_ideal_spec = h3 - h4s
w_turb_actual_spec = eta_turbine * w_turb_ideal_spec
h4 = h3 - w_turb_actual_spec
T4 = PropsSI("T", "P", P4, "H", h4, "Water")
# Use P and H to find S for state 4, as T4 is very close to saturation temperature
s4 = PropsSI("S", "P", P4, "H", h4, "Water")

# -------------------------
# RECUPERATOR (2 <-> 2a, 4 -> 4a)
# Simple enthalpy-effectiveness model (as in the report)
# -------------------------
h2a = h2 + recup_eff * (h4 - h2)
h4a = h4 - (h2a - h2)
P2a = P2
P4a = P4
# Obtain temperatures and entropies
T2a = PropsSI("T", "P", P2a, "H", h2a, "Water")
s2a = PropsSI("S", "P", P2a, "H", h2a, "Water")
T4a = PropsSI("T", "P", P4a, "H", h4a, "Water")
s4a = PropsSI("S", "P", P4a, "H", h4a, "Water")

# -------------------------
# State qualities where applicable
# -------------------------
x2 = try_quality(P2, T2)
x2a = try_quality(P2a, T2a)
x3 = try_quality(P3, T_3)
x4 = try_quality(P4, T4)
x4a = try_quality(P4a, T4a)

# -------------------------
# Heat and work terms (W and kW)
# -------------------------
Q_ev_spec = h3 - h2a               # J/kg (boiler)
Q_ev = m_dot * Q_ev_spec           # W

Q_con_spec = h4a - h1              # J/kg (condenser)
Q_con = m_dot * Q_con_spec         # W

Q_rec_spec = h4 - h4a             # J/kg
Q_rec = m_dot * Q_rec_spec        # W

W_turb_spec = w_turb_actual_spec   # J/kg
W_turb = m_dot * W_turb_spec       # W

W_pump_spec = w_p_actual_spec      # J/kg
W_pump = m_dot * W_pump_spec       # W

W_net = W_turb - W_pump            # W

# -------------------------
# Entropy-generation terms (following the EES equation forms in the report)
# Units: W/K before conversion to kW/K for printing
# -------------------------
T_source = T_3  # The report uses turbine inlet temperature as source (K)
T_sink = T_1    # The report uses condenser outlet temperature as sink (K)

S_p = m_dot * (s2 - s1)
S_turb = m_dot * (s4 - s3)
S_ev = m_dot * (s3 - s2a) - Q_ev / T_source
S_con = m_dot * (s1 - s4a) + Q_con / T_sink
S_rec = m_dot * (s2a + s4a - s2 - s4)

S_gen_total = S_p + S_turb + S_ev + S_con + S_rec

# -------------------------
# Efficiencies
# -------------------------
nth = W_net / Q_ev if Q_ev != 0 else float("nan")
# Exergy efficiency as written in the report
exergy_denominator = Q_ev * (1.0 - T0 / T_source)
nex = W_net / exergy_denominator if exergy_denominator != 0 else float("nan")

# -------------------------
# Convert units for printing
# -------------------------
def print_state(label, P, T_K, h_Jkg, s_JkgK, x):
    print(f"{label}:")
    print(f" P = {P / 1000.0:.3f} kPa")
    print(f" T = {T_K - 273.15:.3f} °C")
    print(f" h = {kJ(h_Jkg):.3f} kJ/kg")
    print(f" s = {kjperkgK(s_JkgK):.6f} kJ/kg·K")
    if x is None:
        print(" x = (not applicable / single-phase)")
    else:
        print(f" x = {x:.6f}")
    print("")


print("\n=== State properties (matching report output labels) ===\n")
print_state("State 1 (condenser outlet, pump inlet)", P1, T_1, h1, s1, x1)
print_state("State 2 (pump discharge)", P2, T2, h2, s2, x2)
print_state("State 2a (after recuperator, feed to boiler)", P2a, T2a, h2a, s2a, x2a)
print_state("State 3 (turbine inlet)", P3, T_3, h3, s3, x3)
print_state("State 4 (turbine exit)", P4, T4, h4, s4, x4)
print_state("State 4a (after recuperator, to condenser)", P4a, T4a, h4a, s4a, x4a)

print("=== Cycle performance quantities ===\n")
print(f"Mass flow rate m = {m_dot:.3f} kg/s")
print(f"Pump work W_p = {kJ(W_pump):.3f} kW (positive = input)")
print(f"Turbine work W_turb = {kJ(W_turb):.3f} kW (positive = output)")
print(f"Net work W_net = {kJ(W_net):.3f} kW")
print(f"Boiler heat input Q_ev = {kJ(Q_ev):.3f} kW")
print(f"Condenser heat rejection Q_con = {kJ(Q_con):.3f} kW")
print(f"Recuperator heat transfer Q_rec = {kJ(Q_rec):.3f} kW")

print("\n=== Entropy-generation terms (units: kW/K) ===\n")
print(f"S_p (pump) = {S_p / 1000.0:.6f} kW/K")
print(f"S_turb (turbine) = {S_turb / 1000.0:.6f} kW/K")
print(f"S_ev (evaporator) = {S_ev / 1000.0:.6f} kW/K")
print(f"S_con (condenser) = {S_con / 1000.0:.6f} kW/K")
print(f"S_rec (recuperator) = {S_rec / 1000.0:.6f} kW/K")
print(f"Total entropy generation = {S_gen_total / 1000.0:.6f} kW/K")

print("\n=== Efficiencies ===\n")
print(f"Thermal efficiency (nth) = {nth * 100.0:.4f} %")
print(f"Exergy efficiency (nex) = {nex * 100.0:.4f} %")

# Quick numeric summary using the report's EES-like labels
print("\n=== Quick numeric summary (EES-like labels) ===")
print(f"h1 = {kJ(h1):.4f} kJ/kg, h2 = {kJ(h2):.4f} kJ/kg, h2a = {kJ(h2a):.4f} kJ/kg")
print(f"h3 = {kJ(h3):.4f} kJ/kg, h4 = {kJ(h4):.4f} kJ/kg, h4a = {kJ(h4a):.4f} kJ/kg")
print(f"s1 = {kjperkgK(s1):.6f} kJ/kgK, s2 = {kjperkgK(s2):.6f} kJ/kgK, s3 = {kjperkgK(s3):.6f} kJ/kgK")
print(f"m = {m_dot:.3f} kg/s, W_net = {kJ(W_net):.3f} kW")
