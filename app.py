from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        
        user_data = {
            'navn': request.form.get('navn'),
            'adresse': request.form.get('adresse'),
            'epost': request.form.get('epost'),
            'telefon': request.form.get('telefon'),
            'dato': request.form.get('dato')
        }
        
        
        typer = request.form.getlist('type[]')
        antall = request.form.getlist('antall[]')
        
        bestilling = zip(typer, antall)
        
        return render_template('index.html', user=user_data, bestilling=bestilling, success=True)
    
    return render_template('index.html', success=False)

if __name__ == '__main__':
    app.run(debug=True)