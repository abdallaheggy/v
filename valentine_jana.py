import streamlit as st
import time
from streamlit.components.v1 import html

st.set_page_config(page_title="💌 For Jana", page_icon="❤️", layout="centered")

# Background + styling
st.markdown("""
<style>
body {
    background: linear-gradient(to bottom right, #ffdde1, #ee9ca7);
}
h1, h2, p {
    text-align: center;
    color: #4a1c1c;
}
.signature {
    margin-top: 40px;
    font-size: 18px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("<h1> Hey Jana 🩵</h1>", unsafe_allow_html=True)
time.sleep(0.6)

st.markdown("<p>I tried debugging my life...</p>", unsafe_allow_html=True)
time.sleep(0.8)

st.markdown("<p>Turns out the missing variable was <b>you</b>.</p>", unsafe_allow_html=True)
time.sleep(0.8)

# Photo of you two
st.image("jana_abdalla.jpg", caption="Us my love🩵", use_container_width=True)
time.sleep(0.8)

st.markdown("<h2>Will you be my Valentine? 💌</h2>", unsafe_allow_html=True)

# YES button (real)
if st.button("YES 🩵"):
    st.balloons()
    st.success("THANKS, You just made me the happiest guy 😁")
    st.markdown("<h2>See you on Valentine’s Day  baby ❤️</h2>", unsafe_allow_html=True)

# Fake NO button that dodges the cursor
html("""
<div style="text-align:center; margin-top:20px;">
    <button id="noBtn" style="
        padding: 10px 20px;
        font-size: 16px;
        background-color: #f08080;
        border: none;
        border-radius: 8px;
        color: white;
        position: relative;
    ">
        No 🙄
    </button>
</div>

<script>
const btn = document.getElementById("noBtn");

btn.addEventListener("mouseover", () => {
    const x = Math.random() * 300 - 150;
    const y = Math.random() * 200 - 100;
    btn.style.transform = `translate(${x}px, ${y}px)`;
});
</script>
""")

# Signature
st.markdown("""
<div class="signature">
— Always yours,<br>
<b>Abdalla</b> 💖
</div>
""", unsafe_allow_html=True)
