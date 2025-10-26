import plotly.express as px

def plot_farmer_income(df):
    fig = px.line(df, x='date', y='predicted_farmer_income', color='region', title='Predicted Farmer Income')
    return fig

def plot_consumer_price(df):
    fig = px.line(df, x='date', y='predicted_consumer_price', color='region', title='Predicted Consumer Price')
    return fig
