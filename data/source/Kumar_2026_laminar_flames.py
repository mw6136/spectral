"""Laminar burning velocity and thermal thickness of the methane-air flames of Kumar & Gulder (2026), for the
columns sl (m/s), dl (mm), nu (cm2/s) and alpha (cm2/s) of Kumar_2026_Toronto.csv.

Freely propagating, adiabatic flames with GRI-Mech 3.0, as in the source, at 300 K; 1 atm and multicomponent transport
are assumed here (the source does not state them). The thermal thickness is (T_b - T_u)/max|dT/dx|; nu and alpha are
those of the reactants. Takes a few minutes per mixture (tested with Cantera 3.1.0)."""
import cantera as ct
import numpy as np

print(f"{'phi':>4} {'s_L (m/s)':>10} {'delta_L (mm)':>13} {'nu (cm2/s)':>11} {'alpha (cm2/s)':>14}")
for phi in (0.7, 0.8, 0.9, 1.0):
    gas = ct.Solution('gri30.yaml')
    gas.set_equivalence_ratio(phi, 'CH4', 'O2:1, N2:3.76')
    gas.TP = 300.0, ct.one_atm
    nu = gas.viscosity / gas.density
    alpha = gas.thermal_conductivity / (gas.density * gas.cp_mass)
    flame = ct.FreeFlame(gas, width=0.03)
    flame.transport_model = 'multicomponent'
    flame.set_refine_criteria(ratio=2, slope=0.03, curve=0.06)
    flame.solve(loglevel=0, auto=True)
    T, x = flame.T, flame.grid
    dth = (T[-1] - T[0]) / np.max(np.abs(np.gradient(T, x)))
    print(f'{phi:4.1f} {flame.velocity[0]:10.4f} {dth * 1e3:13.3f} {nu * 1e4:11.4f} {alpha * 1e4:14.4f}', flush=True)
