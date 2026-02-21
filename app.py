import math
import streamlit as st
import matplotlib.pyplot as plt
from scipy.stats import norm

# -----------------------------
# Page config
# -----------------------------
st.set_page_config(page_title="CI Teaching Tool", layout="centered")

st.title("📚 Confidence Interval Teaching Tool")
st.subheader("Sample Proportion (Statistics Learning App)")
st.write("Interactive tool for understanding confidence intervals for proportions.")

# -----------------------------
# Sidebar (Teacher Controls)
# -----------------------------
st.sidebar.header("🎓 Instructor Controls")
show_steps = st.sidebar.checkbox("Show Step-by-Step Math", True)
show_wilson = st.sidebar.checkbox("Show Wilson Interval", True)
show_notes = st.sidebar.checkbox("Show Teaching Notes", True)
show_validity = st.sidebar.checkbox("Show Assumption Checks", True)

# -----------------------------
# Inputs
# -----------------------------
st.header("📥 Inputs")

n = st.number_input("Sample size (n)", min_value=1, value=200, step=1)
x = st.number_input("Number of successes (x)", min_value=0, value=60, step=1)
confidence = st.slider("Confidence Level", 0.80, 0.99, 0.95, 0.01)

if x > n:
    st.error("Successes (x) cannot be greater than sample size (n).")
    st.stop()

# -----------------------------
# Calculations
# -----------------------------
p_hat = x / n
alpha = 1 - confidence
z = norm.ppf(1 - alpha/2)
se = math.sqrt((p_hat * (1 - p_hat)) / n)
me = z * se

lower = p_hat - me
upper = p_hat + me

# Wilson interval
denom = 1 + (z**2 / n)
center = (p_hat + (z**2)/(2*n)) / denom
margin = (z / denom) * math.sqrt((p_hat*(1-p_hat)/n) + (z**2/(4*n**2)))
w_lower = center - margin
w_upper = center + margin

# -----------------------------
# Results
# -----------------------------
st.header("📊 Results")

st.metric("Sample Proportion (p̂)", f"{p_hat:.4f}")
st.metric("Margin of Error", f"{me:.4f}")

st.success(f"**{int(confidence*100)}% Confidence Interval (Normal/Z):**  \n({lower:.4f}, {upper:.4f})")

if show_wilson:
    st.info(f"**Wilson Confidence Interval:**  \n({w_lower:.4f}, {w_upper:.4f})")

# -----------------------------
# Interpretation
# -----------------------------
st.subheader("🧠 Interpretation")
st.write(
    f"We are **{int(confidence*100)}% confident** that the true population proportion "
    f"lies between **{lower:.3f} and {upper:.3f}**."
)

st.caption("⚠️ This does NOT mean there is a probability the true value is in the interval. "
           "It means the method captures the true value this percentage of the time over repeated samples.")

# -----------------------------
# Step-by-step math
# -----------------------------
if show_steps:
    st.subheader("📐 Step-by-Step (Normal/Z Method)")
    st.latex(r"p̂ = \frac{x}{n}")
    st.latex(r"SE = \sqrt{\frac{p̂(1-p̂)}{n}}")
    st.latex(r"ME = z \times SE")
    st.write(f"z-score = {z:.4f}")
    st.write(f"Standard Error = {se:.6f}")
    st.write(f"Margin of Error = {me:.6f}")

# -----------------------------
# Validity check
# -----------------------------
if show_validity:
    st.subheader("⚠ Assumption Check (Normal Approximation Rule)")
    np_val = n * p_hat
    n1p_val = n * (1 - p_hat)
    
    st.write(f"np = {np_val:.2f}")
    st.write(f"n(1−p̂) = {n1p_val:.2f}")
    
    if np_val >= 10 and n1p_val >= 10:
        st.success("Normal approximation is appropriate.")
    else:
        st.error("Normal approximation may be inaccurate → Prefer Wilson interval.")

# -----------------------------
# Visualization
# -----------------------------
st.subheader("📈 Confidence Interval Visualization")

fig = plt.figure()
plt.plot([lower, upper], [0, 0], linewidth=6)
plt.scatter([p_hat], [0], s=100)
plt.yticks([])
plt.xlabel("Proportion")
plt.title("Confidence Interval")
st.pyplot(fig)

# -----------------------------
# Teaching notes
# -----------------------------
if show_notes:
    st.subheader("📘 Teaching Notes")
    st.markdown("""
- **Higher confidence → wider interval**
- **Larger sample size → narrower interval**
- Normal CI is easier to compute
- Wilson CI is more accurate for small samples
- CI ≠ probability statement
- CI is about **method reliability**, not belief
- CI estimates **population parameters** from samples
    """)

st.markdown("---")
st.caption("Built as an interactive statistics teaching tool for classroom use.")