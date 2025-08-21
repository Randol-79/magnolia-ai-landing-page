import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
from datetime import datetime, timedelta

# Data for the timeline chart
phases_data = [
    {
        "phase": "Phase 1",
        "description": "Content Restructuring", 
        "start_week": 1,
        "end_week": 2,
        "budget": "$5k-7k",
        "team": "1 Dev + 1 Content",
        "key_deliverable": "Multi-page hub",
        "milestone": "SEO optimized"
    },
    {
        "phase": "Phase 2", 
        "description": "NLWeb Foundation",
        "start_week": 3,
        "end_week": 4,
        "budget": "$6k-10k", 
        "team": "1 Sr Dev + 1 AI/ML",
        "key_deliverable": "Vector database",
        "milestone": "95% accuracy"
    },
    {
        "phase": "Phase 3",
        "description": "Advanced Features", 
        "start_week": 5,
        "end_week": 6,
        "budget": "$4k-8k",
        "team": "1 Frontend + Backend",
        "key_deliverable": "ROI calculator",
        "milestone": "300% engagement"
    }
]

# Brand colors
colors = ['#1FB8CD', '#DB4545', '#2E8B57']

# Create the timeline chart
fig = go.Figure()

for i, phase in enumerate(phases_data):
    # Add bars for each phase
    fig.add_trace(go.Bar(
        x=[phase['end_week'] - phase['start_week'] + 1],
        y=[phase['phase']],
        base=[phase['start_week'] - 1],
        orientation='h',
        name=phase['description'],
        marker_color=colors[i],
        hovertemplate=(
            f"<b>{phase['phase']}: {phase['description']}</b><br>" +
            f"Weeks: {phase['start_week']}-{phase['end_week']}<br>" +
            f"Budget: {phase['budget']}<br>" +
            f"Team: {phase['team']}<br>" +
            f"Deliverable: {phase['key_deliverable']}<br>" +
            f"Outcome: {phase['milestone']}<br>" +
            "<extra></extra>"
        ),
        cliponaxis=False
    ))

# Add budget and team info as text on bars
budget_team_info = [
    {"week": 1.5, "text": "$5k-7k<br>1 Dev + Content", "y": 0},
    {"week": 3.5, "text": "$6k-10k<br>Sr Dev + AI/ML", "y": 1},
    {"week": 5.5, "text": "$4k-8k<br>Frontend + Backend", "y": 2}
]

for info in budget_team_info:
    fig.add_trace(go.Scatter(
        x=[info["week"]], 
        y=[info["y"]],
        mode='text',
        text=[info["text"]],
        textposition='middle center',
        showlegend=False,
        textfont=dict(size=10, color='white', family='Arial Black'),
        cliponaxis=False
    ))

# Add deliverable annotations
deliverables = [
    {"week": 0.3, "text": "Multi-page hub", "y": 0},
    {"week": 2.7, "text": "Vector database", "y": 1}, 
    {"week": 4.7, "text": "ROI calculator", "y": 2}
]

for deliverable in deliverables:
    fig.add_trace(go.Scatter(
        x=[deliverable["week"]], 
        y=[deliverable["y"]],
        mode='text',
        text=[deliverable["text"]],
        textposition='middle left',
        showlegend=False,
        textfont=dict(size=9, color='black'),
        cliponaxis=False
    ))

# Add outcome milestones
outcomes = [
    {"week": 2.3, "text": "SEO optimized", "y": 0},
    {"week": 4.3, "text": "95% accuracy", "y": 1}, 
    {"week": 6.3, "text": "300% engagement", "y": 2}
]

for outcome in outcomes:
    fig.add_trace(go.Scatter(
        x=[outcome["week"]], 
        y=[outcome["y"]],
        mode='text',
        text=[outcome["text"]],
        textposition='middle right',
        showlegend=False,
        textfont=dict(size=9, color='black'),
        cliponaxis=False
    ))

# Update layout
fig.update_layout(
    title="NLWeb Roadmap: Budget, Teams & Milestones",
    xaxis_title="Week",
    yaxis_title="Phase",
    barmode='overlay',
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5),
    showlegend=True
)

# Update axes
fig.update_xaxes(
    range=[0, 7],
    tickvals=[1, 2, 3, 4, 5, 6],
    ticktext=['Wk 1', 'Wk 2', 'Wk 3', 'Wk 4', 'Wk 5', 'Wk 6']
)

fig.update_yaxes(
    categoryorder='array',
    categoryarray=['Phase 3', 'Phase 2', 'Phase 1']
)

# Save the chart
fig.write_image("nlweb_roadmap_timeline.png")