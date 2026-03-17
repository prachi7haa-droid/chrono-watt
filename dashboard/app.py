# ---------------- IMPORT FIX ----------------
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# ---------------- IMPORTS ----------------
import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import plotly.graph_objects as go
import streamlit.components.v1 as components
from models.reuse_engine import suggest_reuse
import json

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Chrono-Watt", layout="wide")

# ---------------- DARK UI ----------------
def load_css():
    st.markdown("""
    <style>
    .stApp { background-color: #020617; color: white; }
    h1, h2, h3, p { color: white !important; }
    </style>
    """, unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    return pd.read_csv("data/factory_data.csv")

@st.cache_resource
def load_model():
    return joblib.load("models/anomaly.pkl")

# ---------------- HEADER ----------------
def render_header():
    st.title("⚡ Chrono-Watt Dashboard")
    st.caption("AI Smart Factory Monitoring")

# ---------------- METRICS ----------------
def render_metrics(df):
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Energy", int(df["energy"].sum()))
    c2.metric("Avg Heat", round(df["heat"].mean(), 1))
    c3.metric("Anomalies", int((df["anomaly"] == -1).sum()))
    c4.metric("Machines", df["machine"].nunique())

# ---------------- GRAPH ----------------
def render_graph(df):
    st.subheader("📈 Energy Trend")
    fig = px.line(df, x="time", y="energy", color="machine")
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

# ---------------- FLOW ----------------
def render_flow():
    st.subheader("🔀 Energy Flow")
    fig = go.Figure(go.Sankey(
        node=dict(label=["A", "B", "C"]),
        link=dict(source=[0,1], target=[1,2], value=[20,15])
    ))
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)

# ---------------- REUSE ----------------
def render_reuse(df):
    st.subheader("🔁 Reuse Suggestions")
    res = suggest_reuse(df)
    if res:
        for r in res:
            st.success(r)
    else:
        st.info("No reuse opportunities")

# ---------------- 3D VIEW (SMART COLOR) ----------------
def render_3d_view(df):
    st.subheader("🎮 Live 3D Factory")

    # Prepare data
    machines = df.groupby("machine").mean(numeric_only=True).reset_index()

    data = []
    for _, row in machines.iterrows():
        data.append({
            "machine": str(row["machine"]),
            "energy": float(row["energy"]),
            "anomaly": int(row["anomaly"])
        })

    st.write("DEBUG DATA:", data)

    html = f"""
    <html>
    <body style="margin:0;background:#020617;">
    <script src="https://cdn.jsdelivr.net/npm/three@0.158.0/build/three.min.js"></script>

    <script>
    const DATA = {json.dumps(data)};
    console.log("DATA:", DATA);

    // -------- SCENE --------
    const scene = new THREE.Scene();
    scene.background = new THREE.Color(0x020617);

    const camera = new THREE.PerspectiveCamera(75, window.innerWidth/500, 0.1, 1000);
    const renderer = new THREE.WebGLRenderer();
    renderer.setSize(window.innerWidth, 500);
    document.body.appendChild(renderer.domElement);

    const light = new THREE.PointLight(0xffffff, 2);
    light.position.set(5,5,5);
    scene.add(light);

    // -------- SMART COLOR LOGIC --------
    const energies = DATA.map(d => d.energy);
    const minE = Math.min(...energies);
    const maxE = Math.max(...energies);

    function getColor(e, a) {{
        if (a === -1) return 0xff0000;

        let norm = (e - minE) / (maxE - minE + 0.0001);

        if (norm > 0.66) return 0xff0000;   // high
        if (norm > 0.33) return 0xffff00;   // mid
        return 0x00ff00;                    // low
    }}

    const cubes = [];

    DATA.forEach((m, i) => {{
        const color = getColor(m.energy, m.anomaly);

        const cube = new THREE.Mesh(
            new THREE.BoxGeometry(),
            new THREE.MeshStandardMaterial({{
                color: color,
                emissive: color,
                emissiveIntensity: 0.4
            }})
        );

        cube.position.x = (i - 1) * 3;
        scene.add(cube);
        cubes.push(cube);
    }});

    camera.position.z = 8;

    // -------- ANIMATION --------
    function animate() {{
        requestAnimationFrame(animate);

        cubes.forEach(c => c.rotation.y += 0.01);

        renderer.render(scene, camera);
    }}

    animate();
    </script>
    </body>
    </html>
    """

    components.html(html, height=520)

# ---------------- MAIN ----------------
def main():
    load_css()
    render_header()

    df = load_data()
    model = load_model()

    df["anomaly"] = model.predict(df[["energy","heat","vibration"]])

    render_metrics(df)
    render_graph(df)
    render_flow()
    render_reuse(df)
    render_3d_view(df)

# ---------------- RUN ----------------
if __name__ == "__main__":
    main()