import streamlit as st
import matplotlib.pyplot as plt


st.set_page_config(page_title="Geometry Quest — Papan Misi", page_icon="🎲", layout="wide")

MISSIONS = [
    {
        "name": "Gerbang Translasi", "topic": "Translasi", "icon": "🚪",
        "story": "Geser segitiga untuk membuka gerbang pertama.",
        "points": [(1, 1), (4, 1), (2, 3)],
        "steps": [("translasi", (2, 1))],
        "instruction": "Translasikan setiap titik dengan vektor T = (2, 1).",
        "formula": "(x, y) → (x + 2, y + 1)",
    },
    {
        "name": "Cermin Hutan", "topic": "Refleksi", "icon": "🌲",
        "story": "Temukan bayangan segitiga pada cermin sumbu-Y.",
        "points": [(-4, 1), (-2, 1), (-3, 4)],
        "steps": [("refleksi_y", None)],
        "instruction": "Refleksikan segitiga terhadap sumbu-Y.",
        "formula": "(x, y) → (−x, y)",
    },
    {
        "name": "Menara Rotasi", "topic": "Rotasi", "icon": "🗼",
        "story": "Putar simbol kuno untuk menemukan jalan ke menara.",
        "points": [(1, 1), (3, 1), (2, 4)],
        "steps": [("rotasi_90", None)],
        "instruction": "Rotasikan 90° berlawanan arah jarum jam, pusat O(0, 0).",
        "formula": "(x, y) → (−y, x)",
    },
    {
        "name": "Portal Dilatasi", "topic": "Dilatasi", "icon": "🌀",
        "story": "Perbesar segitiga agar dapat melewati portal.",
        "points": [(1, 1), (2, 1), (1, 3)],
        "steps": [("dilatasi", 2)],
        "instruction": "Dilatasikan dengan faktor skala k = 2 dan pusat O(0, 0).",
        "formula": "(x, y) → (2x, 2y)",
    },
    {
        "name": "Peti Terakhir", "topic": "Misi final", "icon": "🏆",
        "story": "Gabungkan dua transformasi untuk membuka peti harta.",
        "points": [(1, 1), (2, 1), (1, 2)],
        "steps": [("translasi", (1, 0)), ("rotasi_90", None)],
        "instruction": "Translasikan dengan T = (1, 0), lalu rotasikan 90° berlawanan arah jarum jam berpusat di O(0, 0).",
        "formula": "Tahap 1: (x, y) → (x + 1, y). Tahap 2: (x, y) → (−y, x).",
    },
]

st.markdown("""
<style>
:root { --ink:#283b32; --forest:#285b45; --leaf:#6d9b58; --cream:#fff8e9; --gold:#f3bd4f; }
.stApp { background: linear-gradient(180deg,#e7f0d9 0,#f7f3e7 360px,#f7f3e7 100%); color:var(--ink); }
html, body, [class*="css"] { font-family:'Trebuchet MS',Arial,sans-serif; }
.block-container { max-width:1200px; padding-top:1.6rem; padding-bottom:3rem; }
.hero { background:linear-gradient(120deg,#234c3c,#39724e); color:#fff8e9; border:3px solid #193f30; border-radius:26px; padding:26px 30px; box-shadow:0 8px 0 #193f30; position:relative; overflow:hidden; }
.hero:after { content:'🎲'; position:absolute; font-size:100px; right:34px; top:4px; opacity:.18; transform:rotate(14deg); }
.hero h1 { color:#fff8e9; margin:0; font-weight:900; font-size:2.45rem; }
.hero p { margin:.35rem 0 0; font-size:1.06rem; color:#e4eedb; }
.hud { background:#fff8e9; border:2px solid #d9c998; border-radius:18px; padding:13px 18px; text-align:center; min-height:78px; box-shadow:0 4px 0 #d9c998; }
.hud strong { display:block; color:#285b45; font-size:1.35rem; }
.hud span { color:#657466; font-size:.88rem; font-weight:700; }
.section-title { color:#285b45; font-weight:900; font-size:1.45rem; margin:.5rem 0 .2rem; }
.board-card { background:#fff8e9; border:2px solid #d9c998; border-radius:18px; padding:15px 14px; text-align:center; min-height:139px; box-shadow:0 4px 0 #d9c998; }
.board-card.active { border:3px solid #e3a92f; box-shadow:0 5px 0 #c58a1e; transform:translateY(-3px); }
.board-card.done { background:#e5f0db; border-color:#84a86d; box-shadow:0 4px 0 #6d915a; }
.board-card.locked { filter:saturate(.35); opacity:.72; }
.board-icon { font-size:1.8rem; }
.board-name { color:#283b32; font-weight:900; font-size:.96rem; margin-top:3px; }
.board-state { color:#657466; font-size:.78rem; font-weight:800; margin-top:3px; }
.panel { background:#fffdf7; border:2px solid #e4dcc4; border-radius:20px; padding:18px 20px; margin-bottom:14px; }
.stButton > button, .stFormSubmitButton > button { border-radius:12px; font-weight:900; border:2px solid #285b45; }
.stButton > button[kind="primary"], .stFormSubmitButton > button[kind="primary"] { background:#eab544; color:#263b30; border-color:#c69124; }
div[data-testid="stProgressBar"] > div > div { background:#6d9b58; }
</style>
""", unsafe_allow_html=True)


def apply_step(points, step):
    kind, value = step
    result = []
    for x, y in points:
        if kind == "translasi":
            a, b = value
            result.append((x + a, y + b))
        elif kind == "refleksi_y":
            result.append((-x, y))
        elif kind == "rotasi_90":
            result.append((-y, x))
        elif kind == "dilatasi":
            result.append((value * x, value * y))
    return result


def solve_mission(mission):
    result = mission["points"]
    for step in mission["steps"]:
        result = apply_step(result, step)
    return result


def coords_text(points):
    return "  |  ".join(f"{chr(65+i)}=({x}, {y})" for i, (x, y) in enumerate(points))


def draw_plane(original, transformed=None):
    fig, ax = plt.subplots(figsize=(6, 5))
    fig.patch.set_facecolor("#fffdf7")
    ax.set_facecolor("#fffdf7")
    ax.axhline(0, color="#596b5c", linewidth=1.2)
    ax.axvline(0, color="#596b5c", linewidth=1.2)
    ax.grid(True, linestyle=":", alpha=.55, color="#93a28c")
    all_pts = list(original) + (list(transformed) if transformed is not None else [])
    xs, ys = [p[0] for p in all_pts], [p[1] for p in all_pts]
    ax.set_xlim(min(xs + [-5]) - 2, max(xs + [5]) + 2)
    ax.set_ylim(min(ys + [-5]) - 2, max(ys + [5]) + 2)
    ax.set_aspect("equal", adjustable="box")

    def polygon(points, color, label, suffix):
        closed = points + [points[0]]
        ax.plot([p[0] for p in closed], [p[1] for p in closed], marker="o", linewidth=2.4,
                markersize=6, label=label, color=color)
        for i, (x, y) in enumerate(points):
            ax.annotate(f"{suffix}{chr(65+i)} ({x},{y})", (x, y), textcoords="offset points",
                        xytext=(5, 7), fontsize=8, color="#283b32", fontweight="bold")

    polygon(original, "#3977a5", "Bangun awal", "")
    if transformed is not None:
        polygon(transformed, "#e6a52e", "Bayangan", "′")
    ax.set_xlabel("Sumbu X", color="#283b32")
    ax.set_ylabel("Sumbu Y", color="#283b32")
    ax.tick_params(colors="#596b5c")
    ax.legend(loc="best", frameon=True, facecolor="#fffdf7", edgecolor="#d9c998")
    fig.tight_layout()
    return fig


for key, default in (("unlocked", 0), ("scores", {}), ("checked", {}), ("current_mission", 0), ("game_round", 0)):
    if key not in st.session_state:
        st.session_state[key] = default

st.markdown("<div class='hero'><h1>🎲 Geometry Quest</h1><p>Jelajahi papan misi, pecahkan teka-teki koordinat, dan kumpulkan bintang!</p></div>", unsafe_allow_html=True)
st.write("")

completed = len(st.session_state.scores)
hud1, hud2, hud3 = st.columns(3)
with hud1:
    st.markdown(f"<div class='hud'><strong>⭐ {sum(st.session_state.scores.values())} / 500</strong><span>SKOR PETUALANG</span></div>", unsafe_allow_html=True)
with hud2:
    st.markdown(f"<div class='hud'><strong>🗺️ {completed} / {len(MISSIONS)}</strong><span>MISI SELESAI</span></div>", unsafe_allow_html=True)
with hud3:
    player = st.text_input("Nama pemain", value="Petualang", label_visibility="collapsed", placeholder="Nama petualang")
    st.markdown("<div style='text-align:center;color:#657466;font-weight:800;font-size:.82rem'>NAMA PETUALANG</div>", unsafe_allow_html=True)

st.markdown("<div class='section-title'>🧩 Papan perjalanan</div>", unsafe_allow_html=True)
st.progress(completed / len(MISSIONS), text=f"Perjalanan: {completed} dari {len(MISSIONS)} misi selesai")
board_cols = st.columns(len(MISSIONS))
for i, mission in enumerate(MISSIONS):
    is_done = i in st.session_state.scores
    is_open = i <= st.session_state.unlocked
    state = "done" if is_done else ("active" if i == st.session_state.current_mission else ("locked" if not is_open else ""))
    badge = "✅ Selesai" if is_done else ("📍 Sedang dimainkan" if i == st.session_state.current_mission else ("🔒 Terkunci" if not is_open else "▶ Terbuka"))
    with board_cols[i]:
        st.markdown(f"<div class='board-card {state}'><div class='board-icon'>{mission['icon']}</div><div class='board-name'>{i+1}. {mission['name']}</div><div class='board-state'>{badge}</div></div>", unsafe_allow_html=True)
        if st.button("Pilih" if is_open else "Terkunci", key=f"choose_{i}", disabled=not is_open, use_container_width=True):
            st.session_state.current_mission = i
            st.rerun()

st.write("")
idx = min(st.session_state.current_mission, st.session_state.unlocked)
mission = MISSIONS[idx]
expected = solve_mission(mission)
left, right = st.columns([1, 1.15], gap="large")
with left:
    st.markdown(f"<div class='panel'><div class='section-title'>{mission['icon']} Misi {idx+1}: {mission['name']}</div><p>{mission['story']}</p></div>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>🗺️ Peta koordinat</div>", unsafe_allow_html=True)
    st.caption("Bangun awal: " + coords_text(mission["points"]))
    st.pyplot(draw_plane(mission["points"]), use_container_width=True)
with right:
    st.markdown("<div class='section-title'>🎯 Tantanganmu</div>", unsafe_allow_html=True)
    st.info(mission["instruction"])
    st.markdown(f"<div class='panel'><b>🪄 Kartu rumus</b><br>{mission['formula']}</div>", unsafe_allow_html=True)
    st.markdown("**Isi koordinat bayangan A′, B′, dan C′**")
    st.caption("Tip: gunakan papan koordinat dan rumus untuk menghitung setiap titik.")
    with st.form(key=f"answer_form_{idx}_{st.session_state.game_round}"):
        cols = st.columns(3)
        answers = []
        for i, label in enumerate(("A′", "B′", "C′")):
            with cols[i]:
                st.markdown(f"**Titik {label}**")
                x = st.number_input(f"x {label}", value=0, step=1, key=f"x_{st.session_state.game_round}_{idx}_{i}")
                y = st.number_input(f"y {label}", value=0, step=1, key=f"y_{st.session_state.game_round}_{idx}_{i}")
                answers.append((int(x), int(y)))
        submitted = st.form_submit_button("🎲 Periksa jawaban", type="primary", use_container_width=True)

    if submitted:
        correct = answers == expected
        st.session_state.checked[idx] = {"correct": correct, "answer": answers}
        if correct and idx not in st.session_state.scores:
            st.session_state.scores[idx] = 100
            st.session_state.unlocked = max(st.session_state.unlocked, min(idx + 1, len(MISSIONS) - 1))
        st.rerun()

    if idx in st.session_state.checked:
        result = st.session_state.checked[idx]
        if result["correct"]:
            st.success("🎉 Tepat! Kamu mendapat 100 poin dan melangkah ke petak berikutnya.")
        else:
            st.error("Belum tepat. Coba hitung kembali setiap titik, lalu lempar dadu lagi!")
        with st.expander("🔎 Lihat pembahasan"):
            st.write("Koordinat yang benar:", coords_text(expected))
            st.write("Rumus:", mission["formula"])
            for label, point, answer in zip(("A", "B", "C"), mission["points"], expected):
                st.write(f"{label}{point} menghasilkan {label}′{answer}.")
        st.pyplot(draw_plane(mission["points"], expected), use_container_width=True)

if idx == len(MISSIONS) - 1 and idx in st.session_state.scores:
    st.balloons()
    st.success(f"🏆 Selamat, {player}! Kamu menuntaskan seluruh Geometry Quest!")

with st.sidebar:
    st.markdown("## 🎲 Petualang")
    st.write(f"**{player}**")
    st.metric("Bintang terkumpul", f"{sum(st.session_state.scores.values())} / 500")
    st.metric("Petak selesai", f"{completed} / {len(MISSIONS)}")
    st.divider()
    if st.button("🔄 Mulai ulang petualangan", use_container_width=True):
        st.session_state.unlocked = 0
        st.session_state.scores = {}
        st.session_state.checked = {}
        st.session_state.current_mission = 0
        st.session_state.game_round += 1
        st.rerun()
    st.caption("Setiap misi yang selesai memberi 100 bintang.")

st.divider()
with st.expander("📚 Cara bermain"):
    st.markdown("1. Pilih petak misi yang terbuka.\n2. Pelajari rumus dan koordinat bangun awal.\n3. Masukkan koordinat bayangan A′, B′, dan C′.\n4. Periksa jawaban untuk membuka petak berikutnya.\n5. Selesaikan lima misi untuk memenangkan permainan!")
st.caption("Geometry Quest • Papan permainan transformasi geometri")
