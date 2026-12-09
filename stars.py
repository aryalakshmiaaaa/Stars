import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Starry Night & Love Letter", page_icon="🩵", layout="centered")

LOVE_LETTER = (
    "Ni haooo sweet cheeks i know long distance sucks sometimes and I miss you "
    "like crazyyyyeyey but fr you're worth every mileeee I don't know how to "
    "exactly expression my love 😭😖🖐️ So yea that's why I keep making these "
    "stupid things but heheh enjoyy thank you for bearing with my ugly ass 😭💋😋 "
    "I never thought I would be this crazy about someone whom I just know a few "
    "months prior welp here we aree 😍🤯🗿🦖 Hope I don't scary you off with my "
    "weirdness day by dayy 😨😨🐊🐊 I scare myself 💔😖🖐️ Wait what am I saying "
    "yopiieieyieieiiejopeiiei I wanna squish you and never let goooo ughhh few "
    "more months or years or decades or zillion years i get to annoy you irl "
    "everyday hehe, can't waitttt! Lovvvveveee uuuu I know I said it a hundred "
    "times by now but still hehe 👹😋💋"
)

html_code = f"""
<!DOCTYPE html>
<html>
<head>
<style>
  * {{
    box-sizing: border-box;
  }}
  body {{
    margin: 0;
    padding: 12px;
    background: radial-gradient(circle at top, #132238, #090d16 78%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: flex-start;
    min-height: 740px;
    font-family: Arial, sans-serif;
    color: #ffe5ec;
  }}
  canvas {{
    width: 100%;
    max-width: 580px;
    height: auto;
    border-radius: 18px;
    border: 1.5px solid rgba(168, 216, 234, 0.45);
    box-shadow: 0 0 28px rgba(168, 216, 234, 0.2), 0 0 36px rgba(255, 200, 221, 0.16);
  }}
  #reveal-btn {{
    margin-top: 14px;
    padding: 12px 24px;
    font-size: 15px;
    font-weight: bold;
    color: #0f1c2e;
    background: linear-gradient(135deg, #ffc8dd, #bde0fe);
    border: none;
    border-radius: 14px;
    cursor: pointer;
    box-shadow: 0 6px 18px rgba(189, 224, 254, 0.25);
    transition: transform 0.2s ease, opacity 0.2s ease;
  }}
  #reveal-btn:hover {{
    transform: scale(1.03);
    opacity: 0.95;
  }}
  #letter-box {{
    display: none;
    width: 100%;
    max-width: 560px;
    max-height: 215px;
    overflow-y: auto;
    -webkit-overflow-scrolling: touch;
    margin-top: 14px;
    padding: 18px 20px;
    background: rgba(15, 26, 44, 0.94);
    border: 1.5px solid #ffc8dd;
    border-radius: 16px;
    line-height: 1.6;
    font-size: 15px;
    color: #e6f4ff;
    text-align: center;
    box-shadow: 0 0 24px rgba(255, 200, 221, 0.22);
  }}
  #letter-box::-webkit-scrollbar {{
    width: 7px;
  }}
  #letter-box::-webkit-scrollbar-track {{
    background: rgba(189, 224, 254, 0.1);
    border-radius: 10px;
  }}
  #letter-box::-webkit-scrollbar-thumb {{
    background: #ffc8dd;
    border-radius: 10px;
  }}
</style>
</head>
<body>
  <canvas id="sky" width="580" height="410"></canvas>
  <button id="reveal-btn" onclick="toggleLetter()">Press to Reveal Love Letter</button>
  <div id="letter-box">{LOVE_LETTER}</div>

  <script>
    const canvas = document.getElementById("sky");
    const ctx = canvas.getContext("2d");
    const cx = canvas.width / 2;
    const cy = canvas.height / 2 - 6;

    const N = 420;
    const stars = [];
    for (let k = 0; k < N; k++) {{
      const u = 2 * Math.PI * (k / N);
      const bx = 16 * Math.pow(Math.sin(u), 3) * 9.5;
      const by = -(
        13 * Math.cos(u) -
        5 * Math.cos(2 * u) -
        2 * Math.cos(3 * u) -
        Math.cos(4 * u)
      ) * 9.5;

      stars.push({{
        sx: Math.random() * canvas.width,
        sy: Math.random() * canvas.height,
        tx: cx + bx + (Math.random() * 14 - 7),
        ty: cy + by + (Math.random() * 14 - 7),
        size: 1.6 + Math.random() * 2.4,
        color: k % 2 === 0 ? "#ffc8dd" : "#a8d8ea"
      }});
    }}

    const bgStars = Array.from({{ length: 130 }}, (_, idx) => ({{
      x: Math.random() * canvas.width,
      y: Math.random() * canvas.height,
      r: 0.9 + Math.random() * 2.1,
      phase: Math.random() * Math.PI * 2,
      tint: idx % 3 === 0 ? "255, 200, 221" : "189, 224, 254"
    }}));

    const shootingStars = [];

    function spawnShootingStar() {{
      const startX = Math.random() * (canvas.width * 0.85);
      const startY = Math.random() * (canvas.height * 0.45);
      const angle = (Math.PI / 6) + Math.random() * (Math.PI / 8); // ~30-52 deg downward
      const speed = 3.2 + Math.random() * 2.4;
      shootingStars.push({{
        x: startX,
        y: startY,
        vx: Math.cos(angle) * speed,
        vy: Math.sin(angle) * speed,
        len: 42 + Math.random() * 34,
        alpha: 1.0,
        decay: 0.014 + Math.random() * 0.008,
        tint: Math.random() < 0.5 ? "255, 200, 221" : "189, 224, 254"
      }});
    }}

    let frame = 0;
    const totalFrames = 950; // Much slower heart formation
    let tick = 0;

    function animate() {{
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      const grad = ctx.createLinearGradient(0, 0, 0, canvas.height);
      grad.addColorStop(0, "#0b1628");
      grad.addColorStop(1, "#161024");
      ctx.fillStyle = grad;
      ctx.fillRect(0, 0, canvas.width, canvas.height);

      // Twinkling background stars
      tick += 0.05;
      for (const s of bgStars) {{
        const b = 0.5 + 0.5 * Math.sin(tick + s.phase);
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.r * (0.65 + 0.55 * b), 0, Math.PI * 2);
        ctx.fillStyle = `rgba(${{s.tint}}, ${{0.25 + 0.7 * b}})`;
        ctx.fill();
      }}

      // Occasional shooting stars in the background
      if (Math.random() < 0.018 && shootingStars.length < 3) {{
        spawnShootingStar();
      }}

      for (let i = shootingStars.length - 1; i >= 0; i--) {{
        const st = shootingStars[i];
        const mag = Math.hypot(st.vx, st.vy) || 1;
        const tailX = st.x - (st.vx / mag) * st.len;
        const tailY = st.y - (st.vy / mag) * st.len;

        const streak = ctx.createLinearGradient(st.x, st.y, tailX, tailY);
        streak.addColorStop(0, `rgba(255, 255, 255, ${{st.alpha}})`);
        streak.addColorStop(0.45, `rgba(${{st.tint}}, ${{st.alpha * 0.75}})`);
        streak.addColorStop(1, `rgba(${{st.tint}}, 0)`);

        ctx.strokeStyle = streak;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(st.x, st.y);
        ctx.lineTo(tailX, tailY);
        ctx.stroke();

        st.x += st.vx;
        st.y += st.vy;
        st.alpha -= st.decay;

        if (st.alpha <= 0 || st.x > canvas.width + 60 || st.y > canvas.height + 60) {{
          shootingStars.splice(i, 1);
        }}
      }}

      // Slow heart formation
      const progress = Math.min(frame / totalFrames, 1);
      const eased = progress < 0.5
        ? 2 * progress * progress
        : 1 - Math.pow(-2 * progress + 2, 2) / 2;

      for (const stStar of stars) {{
        const x = stStar.sx + (stStar.tx - stStar.sx) * eased;
        const y = stStar.sy + (stStar.ty - stStar.sy) * eased;
        ctx.beginPath();
        ctx.arc(x, y, stStar.size, 0, Math.PI * 2);
        ctx.fillStyle = stStar.color;
        ctx.fill();
      }}

      if (frame < totalFrames) frame += 0.45;
      requestAnimationFrame(animate);
    }}

    animate();

    function toggleLetter() {{
      const box = document.getElementById("letter-box");
      const btn = document.getElementById("reveal-btn");
      if (box.style.display === "block") {{
        box.style.display = "none";
        btn.textContent = "Press to Reveal Love Letter";
      }} else {{
        box.style.display = "block";
        box.scrollTop = 0;
        btn.textContent = "Hide Love Letter";
      }}
    }}
  </script>
</body>
</html>
"""

components.html(html_code, height=760, scrolling=True)

# --- Music Player at the End ---
st.markdown(
    """
    <div style="
        max-width: 580px;
        margin: 12px auto 6px auto;
        padding: 16px 18px;
        border-radius: 18px;
        background: linear-gradient(135deg, rgba(189, 224, 254, 0.14), rgba(255, 200, 221, 0.14));
        border: 1.5px solid #ffc8dd;
        box-shadow: 0 0 22px rgba(168, 216, 234, 0.18);
    ">
        <div style="font-size: 16px; font-weight: bold; color: #ffc8dd; margin-bottom: 4px;">
            🩵 Now Playing: Reflections
        </div>
        <div style="font-size: 13px; color: #bde0fe;">
            The Neighbourhood • Hit play below while reading & watching
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
st.video("https://youtu.be/GJNdR_MKuDM")
