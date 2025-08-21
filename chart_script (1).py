import plotly.graph_objects as go
import pandas as pd

# Create comprehensive data for before/after comparison
# Converting qualitative metrics to numerical scores for visualization
metrics = ['Response Acc', 'Lead Qual Auto', 'Session Dur', 'Agent Access', 'Content Disc', 'Scalability']
before_values = [60, 0, 2, 0, 20, 25]  # Converted qualitative to scores
after_values = [95, 80, 8, 100, 90, 95]  # Corresponding after values

# Custom labels for display
before_labels = ['60%', 'Manual', '2 min', '0%', 'Limited', 'Basic']
after_labels = ['95%+', '80% Auto', '8+ min', '100%', 'Semantic', 'Enterprise']

# Create the grouped bar chart
fig = go.Figure()

# Add Before bars (red)
fig.add_trace(go.Bar(
    name='Before',
    x=metrics,
    y=before_values,
    marker_color='#DB4545',  # Bright red for before
    text=before_labels,
    textposition='auto',
    textfont=dict(size=10, color='white'),
    hovertemplate='<b>%{x}</b><br>Before: %{text}<extra></extra>'
))

# Add After bars (green) 
fig.add_trace(go.Bar(
    name='After',
    x=metrics,
    y=after_values,
    marker_color='#2E8B57',  # Sea green for after
    text=after_labels,
    textposition='auto',
    textfont=dict(size=10, color='white'),
    hovertemplate='<b>%{x}</b><br>After: %{text}<extra></extra>'
))

# Update layout with improved titles
fig.update_layout(
    title='NLWeb AI Transformation Impact',
    xaxis_title='Key Capabilities',
    yaxis_title='Performance Score',
    barmode='group',
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5),
    showlegend=True
)

# Update axes
fig.update_yaxes(range=[0, 105], showgrid=True)
fig.update_xaxes(tickangle=45)

# Save the chart
fig.write_image('nlweb_transformation_comparison.png')