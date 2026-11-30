# Scoping: when did annular eclipses first become possible (start of the "near-perfect eclipse" era)?
# Past lunar distance from cyclostratigraphy, piecewise linear: today 384,400; 1.4 Ga 340,900 (Meyers & Malinverno 2018);
# 2.46 Ga 321,800 (Lantink et al. 2022). Sun: Bahcall et al. 2001 (4.0-8.0 Gyr) + ZAMS 0.897 (rough, linear in between).
import numpy as np
AU=149_597_870.7; R_E=6378.137; R_S0=695_700.0; R_M=0.272508*R_E   # mean lunar radius for annularity
age=np.array([0.0,4.0,4.2,4.4,4.6]); rad=np.array([0.897,0.981,0.987,0.994,1.001])
def sun(t): return np.interp(4.57+t,age,rad)/np.interp(4.57,age,rad)       # t<0 in Gyr
def a_moon(t): return np.interp(-t,[0,1.4,2.46],[384_400,340_900,321_800])  # km
APO_FAC = 406_720/384_400          # most distant apogee today / mean distance
for e_E in (0.0,0.0167,0.058):
    t=np.linspace(0,-2.46,246001)
    moon=R_M/(a_moon(t)*APO_FAC)                    # observer at Earth's limb ~ geocentric distance
    sunang=R_S0*sun(t)/(AU*(1-e_E))                 # Earth at perihelion
    ok=moon<sunang                                  # annular possible
    first=t[np.nonzero(~ok)[0][0]] if (~ok).any() else np.nan
    print(f"e_Earth={e_E}: annulars possible back to about {-first*1e3:.0f} Myr ago")
print("Sun radius 1.5 Gyr ago vs today:", round(float(sun(-1.5)),3))
