import random

import matplotlib.pyplot as plt
import streamlit as st


st.set_page_config(page_title="Geometry Quest — Transformasi", page_icon="🎲", layout="wide")

st.markdown("""
<style>
:root { --ink:#283b32; --forest:#285b45; --cream:#fff8e9; --gold:#f3bd4f; }
.stApp { background:linear-gradient(180deg,#e7f0d9 0,#f7f3e7 350px,#f7f3e7 100%); color:var(--ink); }
.block-container { max-width:1250px; padding-top:1.5rem; padding-bottom:3rem; }
.hero { background:linear-gradient(120deg,#234c3c,#39724e); color:#fff8e9; border:3px solid #193f30; border-radius:25px; padding:24px 28px; box-shadow:0 8px 0 #193f30; }
.hero h1 { color:#fff8e9; margin:0; font-weight:900; font-size:2.3rem; }
.hero p { margin:.35rem 0 0; color:#e4eedb; font-size:1.05rem; }
.panel { background:#fffdf7; border:2px solid #e4dcc4; border-radius:18px; padding:16px 18px; margin-bottom:12px; }
.title { color:#285b45; font-weight:900; font-size:1.3rem; }
.stButton > button { border-radius:12px; font-weight:900; border:2px solid #285b45; }
.stButton > button[kind="primary"] { background:#eab544; color:#263b30; border-color:#c69124; }
</style>
""", unsafe_allow_html=True)


def transform(points, step):
    """Apply one transformation to all vertices and return a new polygon."""
    kind = step["kind"]
    result = []
    for x, y in points:
        if kind == "translasi":
            result.append((x + step["dx"], y + step["dy"]))
        elif kind == "rotasi":
            turns = step["angle"] // 90
            for _ in range(turns):
                x, y = -y, x
            result.append((x, y))
        elif kind == "refleksi":
            result.append((x, -y) if step["axis"] == "Sumbu-X" else (-x, y))
        elif kind == "dilatasi":
            result.append((step["factor"] * x, step["factor"] * y))
    return result


def apply_steps(points, steps):
    result = list(points)
    for step in steps:
        result = transform(result, step)
    return result


def make_random_triangle():
    grid = [(x, y) for x in range(-4, 5) for y in range(-4, 5)]
    while True:
        points = random.sample(grid, 3)
        (x1, y1), (x2, y2), (x3, y3) = points
        area2 = (x2 - x1) * (y3 - y1) - (y2 - y1) * (x3 - x1)
        if area2 != 0:
            return points


def random_step():
    kind = random.choice(["translasi", "rotasi", "refleksi", "dilatasi"])
    if kind == "translasi":
        dx = random.choice([-3, -2, -1, 1, 2, 3])
        dy = random.choice([-3, -2, -1, 1, 2, 3])
        return {"kind": kind, "dx": dx, "dy": dy,
                "text": f"Translasi T = ({dx}, {dy})"}
    if kind == "rotasi":
        angle = random.choice([90, 180, 270])
        return {"kind": kind, "angle": angle,
                "text": f"Rotasi {angle}° berlawanan arah jarum jam, pusat O(0, 0)"}
    if kind == "refleksi":
        axis = random.choice(["Sumbu-X", "Sumbu-Y"])
        return {"kind": kind, "axis": axis, "text": f"Refleksi terhadap {axis}"}
    factor = random.choice([2, 3])
    return {"kind": kind, "factor": factor,
            "text": f"Dilatasi faktor {factor}, pusat O(0, 0)"}


def make_challenge():
    start = make_random_triangle()
    for _ in range(100):
        solution = [random_step() for _ in range(random.randint(1, 3))]
        target = apply_steps(start, solution)
        if target != start:
            return start, target, solution
    fallback = {"kind": "translasi", "dx": 2, "dy": 1,
                "text": "Translasi T = (2, 1)"}
    return start, transform(start, fallback), [fallback]


def plot_polygon(ax, points, color, label, suffix=""):
    closed = points + [points[0]]
    ax.plot([p[0] for p in closed], [p[1] for p in closed], marker="o", markersize=6,
            linewidth=2.4, color=color, label=label)
    for i, (x, y) in enumerate(points):
        ax.annotate(f"{suffix}{chr(65+i)} ({x}, {y})", (x, y), textcoords="offset points",
                    xytext=(5, 7), fontsize=8, color="#283b32", fontweight="bold")


def draw_plane(points, label, color, target=None):
    fig, ax = plt.subplots(figsize=(4.2, 3.6))
    fig.patch.set_facecolor("#fffdf7")
    ax.set_facecolor("#fffdf7")
    ax.axhline(0, color="#596b5c", linewidth=1.1)
    ax.axvline(0, color="#596b5c", linewidth=1.1)
    ax.grid(True, linestyle=":", alpha=.55, color="#93a28c")
    visible = list(points) + (list(target) if target is not None else [])
    xs, ys = [p[0] for p in visible], [p[1] for p in visible]
    margin = max(3, max([abs(v) for v in xs + ys] + [0]) // 2 + 2)
    ax.set_xlim(min(xs + [-margin]) - 1, max(xs + [margin]) + 1)
    ax.set_ylim(min(ys + [-margin]) - 1, max(ys + [margin]) + 1)
    ax.set_aspect("equal", adjustable="box")
    plot_polygon(ax, points, color, label)
    if target is not None:
        plot_polygon(ax, target, "#e6a52e", "Target", "′")
    ax.set_xlabel("Sumbu X")
    ax.set_ylabel("Sumbu Y")
    ax.tick_params(labelsize=8, colors="#596b5c")
    ax.legend(loc="best", fontsize=8, frameon=True, facecolor="#fffdf7", edgecolor="#d9c998")
    fig.tight_layout()
    return fig


def start_new_challenge():
    start, target, solution = make_challenge()
    st.session_state.start_points = start
    st.session_state.target_points = target
    st.session_state.solution = solution
    st.session_state.current_points = list(start)
    st.session_state.steps = []
    st.session_state.round_id += 1


if "round_id" not in st.session_state:
    st.session_state.round_id = 0
    start_new_challenge()

st.markdown("<div class='hero'><h1>🎲 Geometry Quest</h1><p>Ubah bangun awal dengan transformasi sampai tepat menutupi bangun target!</p></div>", unsafe_allow_html=True)
st.write("")

top_left, top_right = st.columns([3, 1])
with top_left:
    st.markdown("### 🧩 Tantangan acak")
    st.caption("Setiap permainan mendapat segitiga awal dan posisi target yang berbeda.")
with top_right:
    if st.button("🎲 Tantangan baru", use_container_width=True):
        start_new_challenge()
        st.rerun()

start_col, target_col, current_col = st.columns(3, gap="medium")
with start_col:
    st.markdown("<div class='panel'><div class='title'>🔵 Bangun awal</div></div>", unsafe_allow_html=True)
    st.pyplot(draw_plane(st.session_state.start_points, "Awal", "#3977a5"), use_container_width=True)
with target_col:
    st.markdown("<div class='panel'><div class='title'>🟡 Bangun target</div></div>", unsafe_allow_html=True)
    st.pyplot(draw_plane(st.session_state.target_points, "Target", "#e6a52e"), use_container_width=True)
with current_col:
    st.markdown("<div class='panel'><div class='title'>🟢 Posisi sekarang</div></div>", unsafe_allow_html=True)
    st.pyplot(draw_plane(st.session_state.current_points, "Posisi sekarang", "#4e8a60",
                         target=st.session_state.target_points), use_container_width=True)

st.markdown("<div class='title'>📍 Masukkan transformasi</div>", unsafe_allow_html=True)
st.caption("Setiap transformasi diterapkan pada hasil langkah sebelumnya. Rotasi dan dilatasi berpusat di O(0, 0).")
solved = st.session_state.current_points == st.session_state.target_points
if solved:
    st.success("🏆 Tepat! Bangun awal sudah berubah menjadi bangun target.")

operation = st.selectbox("Pilih transformasi", ["Translasi", "Rotasi", "Refleksi", "Dilatasi"],
                         key=f"operation_{st.session_state.round_id}_{len(st.session_state.steps)}")
params = st.columns(3)
step = None
if operation == "Translasi":
    with params[0]:
        dx = st.number_input("Geser sumbu X", min_value=-10, max_value=10, value=1,
                             key=f"dx_{st.session_state.round_id}_{len(st.session_state.steps)}")
    with params[1]:
        dy = st.number_input("Geser sumbu Y", min_value=-10, max_value=10, value=1,
                             key=f"dy_{st.session_state.round_id}_{len(st.session_state.steps)}")
    step = {"kind": "translasi", "dx": int(dx), "dy": int(dy),
            "text": f"Translasi T = ({int(dx)}, {int(dy)})"}
elif operation == "Rotasi":
    with params[0]:
        angle = st.selectbox("Sudut rotasi", [90, 180, 270],
                             key=f"angle_{st.session_state.round_id}_{len(st.session_state.steps)}")
    step = {"kind": "rotasi", "angle": angle,
            "text": f"Rotasi {angle}° berlawanan arah jarum jam, pusat O(0, 0)"}
elif operation == "Refleksi":
    with params[0]:
        axis = st.selectbox("Garis cermin", ["Sumbu-X", "Sumbu-Y"],
                            key=f"axis_{st.session_state.round_id}_{len(st.session_state.steps)}")
    step = {"kind": "refleksi", "axis": axis, "text": f"Refleksi terhadap {axis}"}
else:
    with params[0]:
        factor = st.selectbox("Faktor skala", [2, 3],
                              key=f"factor_{st.session_state.round_id}_{len(st.session_state.steps)}")
    step = {"kind": "dilatasi", "factor": factor,
            "text": f"Dilatasi faktor {factor}, pusat O(0, 0)"}

action_col, undo_col, clear_col = st.columns([2, 1, 1])
with action_col:
    if st.button("➕ Terapkan transformasi", type="primary", use_container_width=True, disabled=solved):
        st.session_state.steps.append(step)
        st.session_state.current_points = transform(st.session_state.current_points, step)
        st.rerun()
with undo_col:
    if st.button("↩️ Urungkan", use_container_width=True, disabled=not st.session_state.steps):
        st.session_state.steps.pop()
        st.session_state.current_points = apply_steps(st.session_state.start_points, st.session_state.steps)
        st.rerun()
with clear_col:
    if st.button("🧹 Hapus langkah", use_container_width=True, disabled=not st.session_state.steps):
        st.session_state.steps = []
        st.session_state.current_points = list(st.session_state.start_points)
        st.rerun()

with st.expander("📜 Langkah transformasi yang sudah dimasukkan"):
    if st.session_state.steps:
        for i, item in enumerate(st.session_state.steps, start=1):
            st.write(f"{i}. {item['text']}")
    else:
        st.write("Belum ada transformasi. Pilih operasi pertama di atas.")

with st.expander("💡 Lihat contoh urutan penyelesaian"):
    st.caption("Buka petunjuk hanya jika diperlukan.")
    for i, item in enumerate(st.session_state.solution, start=1):
        st.write(f"{i}. {item['text']}")

st.divider()
with st.expander("📚 Rumus transformasi"):
    st.markdown("""
    - **Translasi** `T = (a, b)`: `(x, y) → (x + a, y + b)`
    - **Rotasi 90°** berlawanan arah jarum jam: `(x, y) → (−y, x)`
    - **Refleksi sumbu-X**: `(x, y) → (x, −y)`
    - **Refleksi sumbu-Y**: `(x, y) → (−x, y)`
    - **Dilatasi** faktor `k`, pusat `O(0, 0)`: `(x, y) → (kx, ky)`
    """)
st.caption("Geometry Quest • Latihan translasi, rotasi, refleksi, dan dilatasi")
