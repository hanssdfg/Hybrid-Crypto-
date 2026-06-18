import streamlit as st
import time

from crypto.baseline_hybrid_model import BaselineHybridModel
from crypto.proposed_hybrid_model import ProposedHybridModel
from crypto.file_encryption import encrypt_file, decrypt_file
from network.secure_channel_simulation import simulate_transmission
from network.attack_simulation import simulate_brute_force, simulate_mitm_interception
from analysis.entropy_analysis import calculate_entropy
from analysis.avalanche_analysis import calculate_avalanche_effect
from analysis.npcr_uaci_analysis import calculate_npcr, calculate_uaci
from analysis.correlation_analysis import calculate_correlation
from visualization.charts import plot_encryption_time_comparison, plot_avalanche_effect, plot_metrics_comparison_radar
from visualization.dashboard_components import display_metric_cards, display_file_info
from visualization.pipeline_visualization import render_encryption_pipeline, render_file_encryption_demonstration
from utils.data_conversion import bytes_to_b64str

st.set_page_config(page_title="Hybrid Encryption Framework", layout="wide", page_icon=":lock:")

st.sidebar.title("Navigation")
page = st.sidebar.radio("Go to", [
    "Encryption Playground",
    "File Encryption",
    "Secure Transmission Simulation",
    "Attack Simulation",
    "Security Metrics Dashboard"
])

st.title("Interactive Hybrid Encryption Framework")

# Initialize models in session state
if "baseline_model" not in st.session_state:
    st.session_state.baseline_model = BaselineHybridModel()
if "proposed_model" not in st.session_state:
    st.session_state.proposed_model = ProposedHybridModel()

baseline = st.session_state.baseline_model
proposed = st.session_state.proposed_model

if page == "Encryption Playground":
    st.header("Encryption Playground")
    plaintext = st.text_area("Enter text to encrypt", "Hello Secure World!")
    
    if st.button("Encrypt & Analyze"):
        pt_bytes = plaintext.encode('utf-8')
        
        # Baseline
        start_b_enc = time.time()
        b_cipher = baseline.encrypt(pt_bytes)
        end_b_enc = time.time()
        
        start_b_dec = time.time()
        b_decrypted = baseline.decrypt(b_cipher)
        end_b_dec = time.time()
        
        # Proposed
        start_p_enc = time.time()
        p_payload = proposed.encrypt(pt_bytes)
        p_cipher = p_payload["ciphertext"]
        end_p_enc = time.time()
        
        start_p_dec = time.time()
        p_decrypted = proposed.decrypt(p_payload)
        end_p_dec = time.time()
        
        # Prepare 1-bit modified text for comparative metrics without re-encrypting later
        pt_mod = bytearray(pt_bytes)
        if len(pt_mod) > 0:
            pt_mod[0] ^= 1
        pt2 = bytes(pt_mod)
        b_c2 = baseline.encrypt(pt2)
        p_c2 = proposed.encrypt(pt2)["ciphertext"]
        
        # Save exact exact state
        st.session_state["plaintext"] = pt_bytes
        st.session_state["ciphertext"] = p_cipher
        st.session_state["payload"] = p_payload
        st.session_state["decrypted_text"] = p_decrypted
        st.session_state["enc_time"] = end_p_enc - start_p_enc
        st.session_state["dec_time"] = end_p_dec - start_p_dec
        
        st.session_state["b_cipher"] = b_cipher
        st.session_state["b_enc_time"] = end_b_enc - start_b_enc
        st.session_state["b_dec_time"] = end_b_dec - start_b_dec
        
        st.session_state["b_c2"] = b_c2
        st.session_state["p_c2"] = p_c2
        
        st.subheader("Baseline Model")
        st.code(bytes_to_b64str(b_cipher))
        
        st.subheader("Proposed Model")
        render_encryption_pipeline(p_payload, "Proposed")
        
        st.write("---")
        st.subheader("Quick Metrics comparison")
        col1, col2 = st.columns(2)
        with col1:
            st.write("**Baseline**")
            st.metric("Encryption Time (s)", f"{(end_b_enc - start_b_enc):.6f}")
            st.metric("Entropy", f"{calculate_entropy(b_cipher):.4f}")
        with col2:
            st.write("**Proposed**")
            st.metric("Encryption Time (s)", f"{(end_p_enc - start_p_enc):.6f}")
            st.metric("Entropy", f"{calculate_entropy(p_cipher):.4f}")

elif page == "File Encryption":
    st.header("File Encryption")
    uploaded_file = st.file_uploader("Upload a file")
    
    if uploaded_file is not None:
        file_bytes = uploaded_file.read()
        
        st.info("Encrypting using Proposed Hybrid Model...")
        enc_result = encrypt_file(file_bytes, proposed)
        
        st.success("File Encrypted successfully!")
        st.download_button(
            label="Download Encrypted File",
            data=enc_result["payload"]["ciphertext"],
            file_name=f"encrypted_{uploaded_file.name}.enc",
            mime="application/octet-stream"
        )
        
        st.info("Decrypting file...")
        dec_result = decrypt_file(enc_result["payload"], proposed)
        st.success("Decrypted successfully!")
        
        display_file_info(
            enc_result["original_size"], 
            enc_result["encrypted_size"], 
            enc_result["encryption_time"], 
            dec_result["decryption_time"]
        )
        
        render_file_encryption_demonstration(uploaded_file.name, file_bytes, enc_result, dec_result)

elif page == "Secure Transmission Simulation":
    st.header("Secure Transmission Simulation")
    message = st.text_input("Message to transmit", "Confidential Data 123")
    
    if st.button("Simulate Transmission"):
        st.markdown("### Sender Panel")
        st.info("Transmitting data...")
        pt_bytes = message.encode('utf-8')
        
        transmission_data = simulate_transmission(proposed, pt_bytes)
        
        st.markdown("### Transmission Channel")
        st.warning("Data in transit (Interceptable by attackers):")
        st.json({
            "ciphertext (Base64)": bytes_to_b64str(transmission_data["interceptable_payload"]["ciphertext"]),
            "nonce (Base64)": bytes_to_b64str(transmission_data["interceptable_payload"]["nonce"]),
            "timestamp": transmission_data["interceptable_payload"]["timestamp"]
        })
        
        st.markdown("### Receiver Panel")
        st.success("Payload Received. Decrypting...")
        decrypted_text = proposed.decrypt(transmission_data["full_payload"]).decode('utf-8')
        st.write(f"**Decrypted message:** {decrypted_text}")

elif page == "Attack Simulation":
    st.header("Attack Simulation")
    
    st.subheader("1. Brute Force Attack on AES-256")
    bf_data = simulate_brute_force()
    st.warning("Attempting to guess the AES key...")
    st.write(bf_data["message"])
    
    st.subheader("2. Man-in-the-Middle (MITM) Interception")
    pt_bytes = "Test Secret Message".encode()
    payload = proposed.encrypt(pt_bytes)
    
    st.info("Attacker intercepts ciphertext and tries to decrypt it with a random guessed key.")
    mitm_result = simulate_mitm_interception({"ciphertext": payload["ciphertext"]})
    
    if not mitm_result["success"]:
        st.error(f"Decryption Failed! Error: {mitm_result['error']}")
        st.write(f"**Reason:** {mitm_result['reason']}")

elif page == "Security Metrics Dashboard":
    st.header("Security Metrics Dashboard")
    
    if "ciphertext" not in st.session_state:
        st.warning("Run encryption in the Text Playground to generate metrics.")
    else:
        st.write("Analyzing metrics from the exact run in the Encryption Playground...")
        
        pt_bytes = st.session_state["plaintext"]
        p_cipher = st.session_state["ciphertext"]
        p_decrypted = st.session_state["decrypted_text"]
        p_enc_time = st.session_state["enc_time"]
        p_dec_time = st.session_state["dec_time"]
        p_c2 = st.session_state["p_c2"]
        
        b_cipher = st.session_state["b_cipher"]
        b_enc_time = st.session_state["b_enc_time"]
        b_dec_time = st.session_state["b_dec_time"]
        b_c2 = st.session_state["b_c2"]
        
        st.markdown("### Encryption Information Used")
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Plaintext Length", f"{len(pt_bytes)} bytes")
        col2.metric("Ciphertext Length", f"{len(p_cipher)} bytes")
        col3.metric("Encryption Time", f"{p_enc_time:.6f} s")
        col4.metric("Decryption Time", f"{p_dec_time:.6f} s")
        
        st.markdown("### Decryption Verification")
        if pt_bytes == p_decrypted:
            st.success("Decryption successful - original plaintext recovered")
        else:
            st.error("Decryption mismatch detected")
            
        st.write("---")
        
        b_avalanche = calculate_avalanche_effect(b_cipher, b_c2)
        b_entropy = calculate_entropy(b_cipher)
        b_npcr = calculate_npcr(b_cipher, b_c2)
        b_uaci = calculate_uaci(b_cipher, b_c2)
        b_corr = calculate_correlation(b_cipher)
        
        p_avalanche = calculate_avalanche_effect(p_cipher, p_c2)
        p_entropy = calculate_entropy(p_cipher)
        p_npcr = calculate_npcr(p_cipher, p_c2)
        p_uaci = calculate_uaci(p_cipher, p_c2)
        p_corr = calculate_correlation(p_cipher)
        
        b_times = {"encryption": b_enc_time, "decryption": b_dec_time}
        p_times = {"encryption": p_enc_time, "decryption": p_dec_time}
        
        b_metrics = {"entropy": b_entropy, "npcr": b_npcr, "uaci": b_uaci, "correlation": b_corr}
        p_metrics = {"entropy": p_entropy, "npcr": p_npcr, "uaci": p_uaci, "correlation": p_corr}
        
        fig_time = plot_encryption_time_comparison(b_times, p_times)
        st.plotly_chart(fig_time, use_container_width=True)
        
        fig_ava = plot_avalanche_effect(b_avalanche, p_avalanche)
        st.plotly_chart(fig_ava, use_container_width=True)
        
        fig_radar = plot_metrics_comparison_radar(b_metrics, p_metrics)
        st.plotly_chart(fig_radar, use_container_width=True)
        
        st.subheader("Raw Metric Values - Proposed Model")
        display_metric_cards(p_metrics)

