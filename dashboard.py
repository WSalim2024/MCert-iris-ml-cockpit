import streamlit as st
import requests
import subprocess
import sys
import os
import time

# --- Configuration ---
API_URL = "http://localhost:80/predict"
CONTAINER_NAME = "iris-backend-container"
IMAGE_NAME = "iris-api"

st.set_page_config(page_title="Iris MLOps Platform", layout="wide", page_icon="🎛️")


# --- Helper Functions for "ClickOps" ---
def run_terminal_command(command, success_msg, error_msg):
    """Executes a shell command and displays output in Streamlit."""
    try:
        result = subprocess.run(
            command,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            shell=True  # Required for Windows command chaining
        )
        st.success(success_msg)
        with st.expander("View Terminal Output"):
            st.code(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        st.error(error_msg)
        st.error(f"Error Code: {e.returncode}")
        with st.expander("View Error Log"):
            st.code(e.stderr)
        return False


def check_container_status():
    """Checks if the specific container is running."""
    try:
        # Check if container is running using docker ps
        result = subprocess.run(
            f'docker ps --filter "name={CONTAINER_NAME}" --format "{{{{.Names}}}}"',
            stdout=subprocess.PIPE,
            shell=True,
            text=True
        )
        return CONTAINER_NAME in result.stdout
    except:
        return False


# --- UI Layout ---
st.title("🎛️ Enterprise MLOps Dashboard")
st.markdown("---")

# Create Tabs for Separation of Concerns
tab_client, tab_admin = st.tabs(["🚀 Client: Prediction", "🛠️ Admin: Pipeline & Infrastructure"])

# ==========================================
# TAB 1: CLIENT SIDE (Prediction)
# ==========================================
with tab_client:
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("Input Features")
        st.markdown("Adjust parameters to simulate sensor data.")
        sepal_l = st.slider("Sepal Length (cm)", 4.0, 8.0, 5.1)
        sepal_w = st.slider("Sepal Width (cm)", 2.0, 4.5, 3.5)
        petal_l = st.slider("Petal Length (cm)", 1.0, 7.0, 1.4)
        petal_w = st.slider("Petal Width (cm)", 0.1, 2.5, 0.2)

    with col2:
        st.subheader("Live Inference")

        # Check if backend is alive before allowing prediction
        try:
            requests.get("http://localhost:80", timeout=1)  # Quick ping (will 404 but proves connection)
            backend_online = True
        except:
            backend_online = False

        if backend_online:
            st.success("🟢 Backend System Online")
            if st.button("Analyze Flower Data", type="primary", use_container_width=True):
                payload = {"input": [sepal_l, sepal_w, petal_l, petal_w]}
                try:
                    with st.spinner('Sending request to Microservice...'):
                        response = requests.post(API_URL, json=payload)
                        result = response.json()

                    if result.get('status') == 'success':
                        pred = result['prediction']
                        names = {0: 'Setosa', 1: 'Versicolor', 2: 'Virginica'}
                        st.metric(label="Predicted Species", value=names.get(pred, "Unknown"))

                        # Images for visual feedback
                        if pred == 0:
                            st.image(
                                "https://upload.wikimedia.org/wikipedia/commons/5/56/Kosaciec_szczecinkowaty_Iris_setosa.jpg",
                                width=300)
                        elif pred == 1:
                            st.image("https://upload.wikimedia.org/wikipedia/commons/4/41/Iris_versicolor_3.jpg",
                                     width=300)
                        elif pred == 2:
                            st.image("https://upload.wikimedia.org/wikipedia/commons/9/9f/Iris_virginica.jpg",
                                     width=300)
                    else:
                        st.error(f"Model Error: {result}")
                except Exception as e:
                    st.error(f"Connection Error: {e}")
        else:
            st.warning("🔴 Backend Offline. Go to the 'Admin' tab to start the Docker Container.")

# ==========================================
# TAB 2: ADMIN SIDE (Operations)
# ==========================================
with tab_admin:
    st.header("Pipeline Operations")

    col_a, col_b, col_c = st.columns(3)

    # --- Step 1: Train ---
    with col_a:
        st.info("Step 1: Data Science")
        st.markdown("**Train & Serialize Model**")
        if st.button("run train_model.py"):
            with st.spinner("Training model..."):
                # Run the python script directly
                cmd = [sys.executable, "train_model.py"]
                if run_terminal_command(cmd, "Model Trained & Saved to /model", "Training Failed"):
                    st.balloons()

    # --- Step 2: Build ---
    with col_b:
        st.info("Step 2: Engineering")
        st.markdown("**Build Docker Image**")
        if st.button("docker build"):
            with st.spinner("Building Container Image... (This may take a minute)"):
                cmd = f"docker build -t {IMAGE_NAME} ."
                run_terminal_command(cmd, f"Image '{IMAGE_NAME}' Built Successfully", "Build Failed")

    # --- Step 3: Deploy ---
    with col_c:
        st.info("Step 3: DevOps")
        st.markdown("**Deploy Container**")

        # Dynamic State Management
        is_running = check_container_status()

        if is_running:
            st.success(f"🟢 {CONTAINER_NAME} is Running")
            if st.button("Stop & Remove Container"):
                with st.spinner("Stopping..."):
                    run_terminal_command(f"docker rm -f {CONTAINER_NAME}", "Container Stopped", "Stop Failed")
                    time.sleep(1)  # Wait for UI update
                    st.rerun()
        else:
            st.error(f"🔴 {CONTAINER_NAME} is Stopped")
            if st.button("Start Container"):
                with st.spinner("Deploying..."):
                    # We add --name to easily find and stop it later
                    cmd = f"docker run -d -p 80:80 --name {CONTAINER_NAME} {IMAGE_NAME}"
                    if run_terminal_command(cmd, "Deployment Successful! API is live on Port 80", "Deployment Failed"):
                        time.sleep(2)  # Give Flask a moment to boot
                        st.rerun()

    st.markdown("---")
    st.caption("Admin Console logs are ephemeral. Check PyCharm terminal for persistent history.")