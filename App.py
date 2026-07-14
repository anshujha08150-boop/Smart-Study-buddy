import streamlit as st
import sympy as sp

# वेबसाइट का लुक और हेडर
st.set_page_config(page_title="Math Solver AI", page_icon="🧮")
st.title("🧮 Smart Study Buddy - Math Solver")
st.write("यहाँ अपनी मैथ प्रॉब्लम लिखें और तुरंत जवाब पाएं!")

# यूज़र से इनपुट लेने के लिए बॉक्स
user_input = st.text_input("अपनी इक्वेशन टाइप करें (जैसे: x**2 - 25):", "x**2 - 25")

# सॉल्व बटन
if st.button("सॉल्व करें (Solve)"):
    try:
        # मैथ सॉल्व करने का लॉजिक
        expression = sp.sympify(user_input)
        x = sp.Symbol('x')
        solution = sp.solve(expression, x)
        
        # वेबसाइट पर हरा बॉक्स दिखाकर रिजल्ट प्रिंट करें
        st.success(f"जवाब (Solution): x = {solution}")
    except Exception as e:
        st.error("कृप्या सही इक्वेशन लिखें। (जैसे: x² को x**2 लिखें)")
      
