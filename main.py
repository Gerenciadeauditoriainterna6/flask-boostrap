from flask import Flask, render_template, url_for, request, flash, redirect
from forms import FormLogin, FormCriarConta
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

lista_usuarios = ['Lira', 'João', 'Alessandra', 'Alon']

app.config['SECRET_KEY'] = '2ccb0788dc3a6e28600ef94908fc0915'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///comunidade.db'

database = SQLAlchemy(app)


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/contato') # Agora com o url_for podemos trocar as rotas sem prejudicar a navegação do site
def contato():
    return render_template('contato.html')

@app.route('/usuarios')
def usuarios():
    return render_template('usuarios.html', lista_usuarios=lista_usuarios) # Aqui foi passado como método uma lista criada dentro de main.py para ser possível ser acessada dentro da route /usuarios

@app.route('/login', methods=["POST", "GET"])
def login():
    form_login = FormLogin()
    form_criarconta = FormCriarConta()

    print("request.form:", request.form)  # mostra o que chegou do formulário
    print("form_login válido:", form_login.validate_on_submit())
    print("form_login erros:", form_login.errors)

    if 'botao_submit_login' in request.form and form_login.validate_on_submit():
        flash(f'Login feito com sucesso no e-mail: {form_login.email.data}', 'alert-success')
        return redirect(url_for('home'))
    
    if 'botao_submit_criarconta' in request.form and form_criarconta.validate_on_submit():
        flash(f'Conta criada para o e-mail: {form_criarconta.email.data}', 'alert-success')
        return redirect(url_for('home'))
    
    return render_template('login.html', form_login=form_login, form_criarconta=form_criarconta)

if __name__ == '__main__':
    app.run(debug=True)

