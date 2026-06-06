from dash import Dash, html


app = Dash()

app.layout = [html.Div(children="Ahoj Tatuldo!", style={"margin-top": "50px"})]

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8050)
