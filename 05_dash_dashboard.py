
"""
05 - Plotly Dash dashboard skeleton
Run: python 05_dash_dashboard.py
This creates a small Dash app showing a sample figure
"""
import dash
from dash import html, dcc
import pandas as pd
import plotly.express as px

df = pd.DataFrame({"category":["A","B","C"], "value":[10,20,30]})

app = dash.Dash(__name__)
fig = px.bar(df, x="category", y="value", title="Sample Dashboard")

app.layout = html.Div([
    html.H1("Project Dashboard"),
    dcc.Graph(figure=fig)
])

if __name__ == "__main__":
    app.run_server(debug=True, port=8050)
