from flask import Flask, render_template 
#importar o flask e o render_template para renderizar o HTML

app = Flask(__name__) 
#agora temos que criar uma rota para o nosso aplicativo, que é a página inicial do nosso site. A rota é definida com o decorador @app.route("/") e a função home() retorna o HTML que será exibido na página inicial.

@app.route("/")
def home():
    return render_template("captcha.html")

@app.route("/parabens")
def parabens():
    return render_template("parabens.html")

if __name__ == "__main__":
    app.run(debug=True)