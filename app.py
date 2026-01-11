import streamlit as st
import subprocess
import os
import requests
import time

# --- CONFIGURATION ---
# We set layout="wide" to ensure all 4 columns fit comfortably
st.set_page_config(page_title="ML Pipeline Admin", layout="wide", page_icon="🚀")

# Initialize Session State for Versioning
if 'version' not in st.session_state:
    st.session_state['version'] = "1.0.0"


# --- HELPER FUNCTIONS ---
def run_command(command):
    """Executes a shell command and returns the output."""
    try:
        # We use strict error checking here
        result = subprocess.run(command, shell=True, capture_output=True, text=True)
        if result.returncode != 0:
            return False, result.stderr
        return True, result.stdout
    except Exception as e:
        return False, str(e)


def increment_version(current_ver, change_type):
    major, minor, patch = map(int, current_ver.split('.'))
    if change_type == "Major (Breaking Changes)":
        return f"{major + 1}.0.0"
    elif change_type == "Minor (New Features)":
        return f"{major}.{minor + 1}.0"
    elif change_type == "Patch (Bug Fixes)":
        return f"{major}.{minor}.{patch + 1}"
    return current_ver


# --- UI HEADER ---
st.title("🚀 Pipeline Operations: Iris Prediction Model")
st.markdown("---")

# Create 4 Columns for the Pipeline Stages
col1, col2, col3, col4 = st.columns(4)

# ===========================
# COLUMN 1: DATA SCIENCE
# ===========================
with col1:
    st.header("1. Data Science")
    st.info("**Action:** Train & Serialize")

    if st.button("Run train_model.py", type="primary"):
        with st.spinner("Training model..."):
            success, output = run_command("python train_model.py")
            if success:
                st.success("Training Successful!")
                st.code(output)
            else:
                st.error("Training Failed")
                st.error(output)

    # --- EDUCATIONAL LAYER ---
    with st.expander("ℹ️ View Logic"):
        st.markdown("### Packaging the Model")
        st.write("We use `joblib` to serialize the model so it can be reused without retraining.")
        st.code("""
# From train_model.py
model = LogisticRegression()
model.fit(X_train, y_train)
joblib.dump(model, 'iris_model.pkl')
        """, language="python")

# ===========================
# COLUMN 2: ENGINEERING
# ===========================
with col2:
    st.header("2. Engineering")

    # --- VERSION CONTROL ---
    st.markdown("#### 📦 Version Control")
    st.write(f"Current: **{st.session_state['version']}**")

    change_type = st.radio(
        "Quantify changes:",
        ["Patch (Bug Fixes)", "Minor (New Features)", "Major (Breaking Changes)"]
    )

    next_version = increment_version(st.session_state['version'], change_type)
    st.caption(f"Next: `{next_version}`")

    st.markdown("#### 🐳 Containerization")
    if st.button(f"Build Image ({next_version})", type="primary"):
        with st.spinner(f"Building iris_model:{next_version}..."):
            cmd = f"docker build -t iris_model:{next_version} ."
            success, output = run_command(cmd)
            if success:
                st.success(f"Built: iris_model:{next_version}")
                st.session_state['version'] = next_version
            else:
                st.error("Build Failed")
                st.error(output)

    # --- EDUCATIONAL LAYER ---
    with st.expander("ℹ️ Dockerfile"):
        st.code("""
FROM python:3.9-slim
WORKDIR /app
COPY . /app
RUN pip install -r requirements.txt
CMD ["python", "serve_model.py"]
        """, language="dockerfile")

# ===========================
# COLUMN 3: DEVOPS
# ===========================
with col3:
    st.header("3. DevOps")
    st.info("**Action:** Deploy & Test")

    if st.button("Start Container", type="primary"):
        # Cleanup old container
        run_command("docker rm -f iris_container")

        # Deploy new container
        cmd = f"docker run -d -p 80:80 --name iris_container iris_model:{st.session_state['version']}"
        success, output = run_command(cmd)

        if success:
            st.success("Container Started!")
            st.info(f"ID: {output[:12]}")
        else:
            st.error("Deployment Failed")
            st.error(output)

    st.markdown("---")

    st.markdown("#### ⚡ Live API Check")
    if st.button("Send Single Payload"):
        try:
            payload = {"input": [5.1, 3.5, 1.4, 0.2]}
            response = requests.post("http://localhost:80/predict", json=payload, timeout=2)
            if response.status_code == 200:
                st.success(f"Result: {response.json()}")
            else:
                st.error(f"Error: {response.text}")
        except Exception as e:
            st.error(f"Connection Error: {e}")

# ===========================
# COLUMN 4: QUALITY ASSURANCE (NEW)
# ===========================
with col4:
    st.header("4. QA & Stress")
    st.warning("**Action:** Stress Test System")

    st.markdown("#### 🧪 Unit Testing")
    if st.button("Run Unit Tests"):
        # Requires test_logic.py to exist
        success, output = run_command("python test_logic.py")
        if success:
            st.success("✅ Logic Verified")
        else:
            st.error("❌ Logic Error Found")
            st.text(output)

    st.markdown("---")

    st.markdown("#### 💥 Load Testing")
    if st.button("Run Stress Test (50 users)"):
        # Requires stress_test.py to exist
        with st.spinner("Simulating traffic..."):
            success, output = run_command("python stress_test.py")
            if success:
                st.success("Stress Test Complete")
                st.text_area("Logs", output, height=200)
            else:
                st.error("Test Script Failed")
                st.error(output)

    # --- EDUCATIONAL LAYER ---
    with st.expander("ℹ️ Test Strategy"):
        st.write("**Unit Tests:** Verify the model file exists and output is integer.")
        st.write("**Stress Test:** Spawns 50 concurrent threads to ensure API doesn't crash under load.")