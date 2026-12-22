import streamlit as st

# ===== Yahan change karo =====
NAAM = "Khapraka"
SORRY_NOTE = """Mujhse ghalti hui aur main usay maanta hoon.
Meri wajah se tumhara dil dukha, iske liye dil se sorry.
Koi bahana nahi dunga, bas koshish karunga ke dobara aisa na ho.
Tum mere liye bohat khaas ho. Maaf kar do na? 🥺"""
# =============================

st.set_page_config(page_title=f"Sorry {NAAM}", page_icon="🌷")

PAGE = """
<style>
body {margin:0; height:600px; font-family:Georgia,serif; text-align:center;
      background:#4a1f4f; color:#fff4f7; border-radius:20px; overflow:hidden;}
h1 {margin:0; padding:50px 16px 10px; font-size:30px;}
p {white-space:pre-line; line-height:1.7; padding:0 24px; font-size:17px;}
button {border:0; border-radius:999px; padding:12px 30px; font-size:17px;
        cursor:pointer; background:#ffd9e4; color:#3b1c4a;}
#popup {display:none; position:fixed; inset:0; background:rgba(0,0,0,.65);}
#box {background:#fff4f7; color:#3b1c4a; margin:170px auto; width:270px;
      height:200px; border-radius:20px; padding-top:10px;}
#yes {margin-right:30px;}
</style>

<h1>Sorry, __NAAM__ 🌷</h1>
<p>__NOTE__</p>
<button id="open">Aik sawal hai 💌</button>

<div id="popup">
  <div id="box">
    <h2 id="q">Do you love me? 🥺</h2>
    <button id="yes">Yes ❤️</button>
    <button id="no" tabindex="-1">No</button>
  </div>
</div>

<script>
const $ = id => document.getElementById(id);
$("open").onclick = () => $("popup").style.display = "block";

function bhaago(e) {
  e.preventDefault();
  const no = $("no");
  let x, y;
  do {
    x = Math.random() * (innerWidth - no.offsetWidth);
    y = Math.random() * (innerHeight - no.offsetHeight);
  } while (Math.hypot(x - e.clientX, y - e.clientY) < 150);
  no.style.position = "fixed";
  no.style.left = x + "px";
  no.style.top = y + "px";
}
["pointerenter", "pointerdown", "click"].forEach(n => $("no").addEventListener(n, bhaago));

$("yes").onclick = () => {
  $("no").style.display = "none";
  $("yes").style.display = "none";
  $("q").innerText = "I love you too! ❤️🥰";
};
</script>
"""

html = PAGE.replace("__NAAM__", NAAM).replace("__NOTE__", SORRY_NOTE)

if hasattr(st, "iframe"):          # naya Streamlit
    st.iframe(html, height=620)
else:                              # purana Streamlit
    import streamlit.components.v1 as components
    components.html(html, height=620)
