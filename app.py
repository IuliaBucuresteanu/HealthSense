import os
import secrets

from flask import Flask, render_template, request

app = Flask(__name__, static_folder="static", static_url_path="/static")
app.secret_key = os.environ.get("FLASK_SECRET_KEY") or secrets.token_hex(32)


@app.route('/', methods=['GET', 'POST'])
def index():
    user = 'test'
    passz = 'test12'

    # luam user ul scris in inputul de login din url param,
    username = request.args.get('username')

    password = request.args.get('password')

    # daca userul scris este identic cu cel setat permitem accesul
    if(username == user):
        return render_template('dashboard.html')


    # Afișați formularul pentru introducerea simptomelor
    return render_template('index.html')

@app.route('/search', methods=['GET', 'POST'])
def search():

    # lista boli cu simptome
    diseases = [{
            'name': 'Depresia Majora',
            'symptoms': ['sentimente persistente de tristete','insomnie','oboseala','hipersomnie']
            },
            {
            'name': 'Schizofrenia',
            'symptoms': ['vorbire rapidă','halucinatii','deliruri','simptome negative',]
            },
            {
            'name': 'Tulburarea de Personalitate Borderline',
            'symptoms': ['frica intensa de abandon','impulsivitate ','comportament suicidar','furie intensa',]
            },
            {
            'name': 'Tulburarea Bipolara',
            'symptoms': ['grandiozitate','comportament imprudent ','vorbire rapida',]
            },
             {
            'name': ' Tulburarea de Anxietate Generalizata',
            'symptoms': ['oboseală ușoara','iritabilitate ','tulburari de somn','agitatie',]
            },
            ]

    # simpptomele scrise de user in input
    searchInput = request.args.get('searchSymptoms')
    # le separam dupa virgula din care rezulta o lista de simptome
    inputArray = searchInput.split(',')

    # lista goala pentru bolile gasite
    foundDiseases = []

    # pentru fiecare simptom din lista de simptome
    for symptom in inputArray:
        # pentru fiecare boala din lista de boli
        for disease in diseases:
            # luam simptomele aferente bolii
            diseaseSymptoms = disease['symptoms']
            # verificam daca simptomul scris de user se afla printre cele ale bolii curente
            for diseaseSymptom in diseaseSymptoms:
                # daca se afla in lista , adaugam boala in lista de boli
                if symptom != "" and symptom in diseaseSymptom:
                    # verificam sa nu existe deja boala in lista
                    if disease['name'] not in foundDiseases:
                        foundDiseases.append(disease['name'])


    print(foundDiseases)

    return render_template('diseases.html', diseases = foundDiseases)

if __name__ == '__main__':
    app.run()
