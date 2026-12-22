
from dash import Dash, html

app = Dash(__name__)

app.layout = html.Div([
    html.H1("Helloeeeeeeeeeeeeeeeee World!"),
    html.P("My first Dash application")
])

if __name__ == "__main__":
    app.run(debug=True)
