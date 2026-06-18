import streamlit as st

def display_metric_cards(metrics_dict: dict, prefix: str = ""):
    """Displays a grid of metric cards."""
    cols = st.columns(4)
    keys = list(metrics_dict.keys())
    
    for i in range(len(keys)):
        col_idx = i % 4
        with cols[col_idx]:
            st.metric(label=f"{prefix} {keys[i].replace('_', ' ').title()}", 
                      value=f"{metrics_dict[keys[i]]:.4f}")

def display_file_info(original_size: int, encrypted_size: int, enc_time: float, dec_time: float):
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Original Size", f"{original_size} bytes")
    col2.metric("Encrypted Size", f"{encrypted_size} bytes")
    col3.metric("Encryption Time", f"{enc_time:.4f} s")
    col4.metric("Decryption Time", f"{dec_time:.4f} s")
