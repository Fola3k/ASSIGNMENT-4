from CoolProp.CoolProp import PropsSI

def state_PT(P, T):
    h = PropsSI('H', 'P', P, 'T', T, 'Water')
    s = PropsSI('S', 'P', P, 'T', T, 'Water')
    v = 1 / PropsSI('D', 'P', P, 'T', T, 'Water')
    return {"P": P, "T": T, "h": h, "s": s, "v": v}

if __name__ == "__main__":
    P = 10e6      # 10 MPa
    T = 773.15    # 500 °C
    state = state_PT(P, T)
    print(state)

def state_Ps(P, s):
    """
    Input:
        P → pressure (Pa)
        s → entropy (J/kg·K)
    Output:
        dict with h, s, v, P, T
    """
