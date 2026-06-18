import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

def plot_encryption_time_comparison(baseline_times: dict, proposed_times: dict):
    """Plots a bar chart comparing encryption/decryption times."""
    df = pd.DataFrame({
        "Model": ["Baseline", "Baseline", "Proposed", "Proposed"],
        "Operation": ["Encryption", "Decryption", "Encryption", "Decryption"],
        "Time (s)": [
            baseline_times.get("encryption", 0),
            baseline_times.get("decryption", 0),
            proposed_times.get("encryption", 0),
            proposed_times.get("decryption", 0)
        ]
    })
    
    fig = px.bar(df, x="Model", y="Time (s)", color="Operation", barmode="group",
                 title="Encryption and Decryption Time Comparison")
    return fig

def plot_avalanche_effect(baseline_avalanche: float, proposed_avalanche: float):
    """Plots a bar chart for Avalanche Effect comparison."""
    df = pd.DataFrame({
        "Model": ["Baseline", "Proposed"],
        "Avalanche Effect (%)": [baseline_avalanche, proposed_avalanche]
    })
    
    # Target line at 50%
    fig = px.bar(df, x="Model", y="Avalanche Effect (%)", color="Model",
                 title="Avalanche Effect Comparison (Ideal is ~50%)")
    fig.add_hline(y=50, line_dash="dash", line_color="green", annotation_text="Ideal (50%)")
    return fig

def plot_metrics_comparison_radar(baseline_metrics: dict, proposed_metrics: dict):
    """Plots a radar chart for various cryptographic metrics."""
    categories = ['Entropy', 'NPCR', 'UACI', 'Correlation']
    
    # Normalize values for radar chart display
    # Entropy: max 8
    # NPCR: max 100
    # UACI: max 33.3
    # Correlation: max 1.0

    baseline_vals = [
        baseline_metrics.get("entropy", 0) / 8.0,
        baseline_metrics.get("npcr", 0) / 100.0,
        baseline_metrics.get("uaci", 0) / 33.3,
        abs(baseline_metrics.get("correlation", 0))
    ]
    
    proposed_vals = [
        proposed_metrics.get("entropy", 0) / 8.0,
        proposed_metrics.get("npcr", 0) / 100.0,
        proposed_metrics.get("uaci", 0) / 33.3,
        abs(proposed_metrics.get("correlation", 0))
    ]
    
    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=baseline_vals,
        theta=categories,
        fill='toself',
        name='Baseline'
    ))
    fig.add_trace(go.Scatterpolar(
        r=proposed_vals,
        theta=categories,
        fill='toself',
        name='Proposed'
    ))

    fig.update_layout(
        polar=dict(radialaxis=dict(visible=True, range=[0, 1])),
        showlegend=True,
        title="Normalized Cryptographic Metrics Radar"
    )
    return fig
