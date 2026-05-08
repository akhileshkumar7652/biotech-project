import streamlit as st
import pickle
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Bioprocess Scale-Up Predictor")

st.title("🧪 AI Bioprocess Scale-Up Predictor")

# Load model safely
try:
    model = pickle.load(open("model.pkl", "rb"))
except:
    st.error("❌ Model not found. Run model.py first.")
    st.stop()

# ================= INPUTS =================
st.subheader("Enter Process Parameters")

volume = st.slider("Volume (L)", 1, 5000, 100)
rpm = st.slider("Agitation Speed (RPM)", 50, 500, 200)
aeration = st.slider("Aeration Rate (vvm)", 0.1, 2.0, 1.0)

# ================= PREDICTION =================
input_data = np.array([[volume, rpm, aeration]])
prediction = model.predict(input_data)[0]

st.subheader(f"📊 Predicted kLa: {round(prediction,2)}")

# ================= RISK ANALYSIS =================
st.subheader("⚠️ Risk Analysis")

if prediction < 120:
    st.warning("Oxygen limitation likely")
elif rpm > 400:
    st.warning("High shear stress risk")
else:
    st.success("Process conditions are stable")

# ================= SUGGESTIONS =================
st.subheader("💡 Suggestions")

if prediction < 120:
    st.write("👉 Increase aeration or agitation")
elif rpm > 400:
    st.write("👉 Reduce RPM to avoid cell damage")
else:
    st.write("👉 Current parameters are optimal")

# ================= GRAPH =================
st.subheader("📈 Aeration vs kLa Trend")

aeration_range = np.linspace(0.1, 2.0, 20)
predictions = [model.predict([[volume, rpm, a]])[0] for a in aeration_range]

plt.figure()
plt.plot(aeration_range, predictions)
plt.xlabel("Aeration (vvm)")
plt.ylabel("kLa")
plt.title("Effect of Aeration on kLa")

st.pyplot(plt)