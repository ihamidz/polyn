# streamlit_app.py
import re
import math
import streamlit as st

st.set_page_config(page_title="Quadratic Zero Intercepts", layout="centered")
st.title("Quadratic zero intercepts (solve y = 0)")
st.write("Enter a quadratic like: 1E-06x2 - 0.0025x + 1.0231")

expr = st.text_input("Polynomial (in x)", value="1E-06x2 - 0.0025x + 1.0231")

def parse_quadratic(s: str):
    """
    Parses strings like:
      '1E-06x2 - 0.0025x + 1.0231'
      '-8E-07x2 - 0.0074x + 0.9998'
    Returns (a, b, c) as floats.
    Assumes:
      - x2 means x squared
      - x means linear term
      - constant term is the remaining number
    """
    s = s.replace(" ", "").lower()
    s = s.replace("×", "*").replace("·", "*")

    # Extract ax2
    m_a = re.search(r'([+\-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+\-]?\d+)?)x2', s)
    if not m_a:
        raise ValueError("Could not find the x2 term (example: 1E-06x2).")
    a = float(m_a.group(1))

    # Remove ax2 part
    s_wo_a = s[:m_a.start()] + s[m_a.end():]

    # Extract bx (but not x2)
    m_b = re.search(r'([+\-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+\-]?\d+)?)x(?!2)', s_wo_a)
    if not m_b:
        raise ValueError("Could not find the x term (example: -0.0025x).")
    b = float(m_b.group(1))

    # Remove bx part, remaining should be constant
    s_wo_ab = s_wo_a[:m_b.start()] + s_wo_a[m_b.end():]
    if s_wo_ab in ("", "+", "-"):
        c = 0.0
    else:
        # Remaining string should be a number like +1.0231 or -0.5
        try:
            c = float(s_wo_ab)
        except ValueError as e:
            raise ValueError(f"Could not parse constant term from: '{s_wo_ab}'") from e

    return a, b, c

def solve_quadratic(a: float, b: float, c: float):
    if a == 0:
        raise ValueError("This is not quadratic (a=0).")
    disc = b*b - 4*a*c
    if disc > 0:
        sqrt_disc = math.sqrt(disc)
        x1 = (-b - sqrt_disc) / (2*a)
        x2 = (-b + sqrt_disc) / (2*a)
        return disc, sorted([x1, x2])
    elif disc == 0:
        x = (-b) / (2*a)
        return disc, [x]
    else:
        return disc, []  # no real roots

if st.button("Solve"):
    try:
        a, b, c = parse_quadratic(expr)
        disc, roots = solve_quadratic(a, b, c)

        st.subheader("Parsed coefficients")
        st.write(f"a = {a}")
        st.write(f"b = {b}")
        st.write(f"c = {c}")

        st.subheader("Result")
        st.write(f"Discriminant (b² − 4ac) = {disc}")

        if len(roots) == 2:
            st.success(f"Two real roots: x ≈ {roots[0]:.6g} and x ≈ {roots[1]:.6g}")
        elif len(roots) == 1:
            st.success(f"One real root (double root): x ≈ {roots[0]:.6g}")
        else:
            st.warning("No real roots (zero intercepts).")
            # If you still want complex roots, you could compute them here.

    except Exception as e:
        st.error(str(e))

st.markdown("---")
st.caption("Tip: use x2 for the squared term, like '5E-07x2 - 0.0035x + 1.0106'.")
