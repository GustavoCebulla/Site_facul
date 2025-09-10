from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Lista para armazenar contatos temporariamente
contatos = []

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/servicos')
def servicos():
    return render_template('servicos.html')

@app.route('/contatos', methods=['GET', 'POST'])
def contatos():  # Mantemos o mesmo nome que o HTML usa
    if request.method == 'POST':
        # Captura os dados do formulário
        nome = request.form.get('nome_e_sobrenome')
        email = request.form.get('email')
        telefone = request.form.get('telefone')
        mensagem = request.form.get('mensagem')
        preferencia_contato = request.form.get('contato')
        receber_informacoes = 'receber_informacoes' in request.form

        # Armazena em memória
        novo_contato = {
            'nome_e_sobrenome': nome,
            'email': email,
            'telefone': telefone,
            'mensagem': mensagem,
            'preferencia_contato': preferencia_contato,
            'receber_informacoes': receber_informacoes
        }
        contatos.append(novo_contato)
        return redirect(url_for('contatos'))

    # Exibe a página de contatos
    return render_template('contatos.html', contatos=contatos)

@app.route('/curriculo')
def curriculo():
    return render_template('curriculo.html')

if __name__ == '__main__':
    app.run(debug=True)
