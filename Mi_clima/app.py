from flask import Flask, render_template, request
import requests

app = Flask(__name__)


API_KEY = "5ed094e3b37448202b4cb84096fd97ba"

@app.route('/', methods=['GET', 'POST'])
def index():
    clima_data = None
    error = None
    
    if request.method == 'POST':
        ciudad = request.form.get('ciudad')
        if ciudad:
           
            url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&units=metric&appid={API_KEY}&lang=es"
            respuesta = requests.get(url)
            
            if respuesta.status_code == 200:
                clima_data = respuesta.json()
            else:
                error = "No pudimos encontrar esa ciudad. Intenta de nuevo."
                
    return render_template('index.html', clima=clima_data, error=error)

if __name__ == '__main__':
    app.run(debug=True)