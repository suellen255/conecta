from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def formulario():
    return render_template('index.html')

@app.route('/cadastro', methods=['POST'])
def cadastro():

    nome = request.form['nome'].strip().title()
    email = request.form['email'].strip().lower()
    telefone = request.form['telefone'].strip()
    cpf = request.form['cpf'].strip()
    cidade = request.form['cidade'].strip().title()
    estado = request.form['estado'].strip().upper()
    curso = request.form['curso'].strip()
    idade = request.form['idade'].strip()
    senha = request.form['senha'].strip()

    erros = []

    # Nome
    if len(nome) < 8:
        erros.append("Nome inválido.")

    # Email
    if '@' not in email or '.com' not in email:
        erros.append("E-mail inválido.")

    # Telefone
    telefone = telefone.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")
    if len(telefone) != 11 or not telefone.isdigit():
        erros.append("Telefone inválido.")

    # CPF
    cpf = cpf.replace(".", "").replace("-", "")
    if len(cpf) != 11 or not cpf.isdigit():
        erros.append("CPF inválido.")

    # Cidade
    if len(cidade) < 3:
        erros.append("Cidade inválida.")

    # Estado
    if len(estado) != 2:
        erros.append("Estado inválido.")

    # Curso
    if curso == "":
        erros.append("Curso obrigatório.")

    # Idade
    if not idade.isdigit():
        erros.append("Idade inválida.")
    elif int(idade) < 16:
        erros.append("Idade mínima é 16 anos.")

    # Senha
    tem_numero = False

    for c in senha:
        if c.isdigit():
            tem_numero = True

    if len(senha) < 8 or not tem_numero:
        erros.append("Senha muito fraca.")

    if erros:
        return "<br>".join(erros)

    return f"""
    <h2>Cadastro realizado com sucesso!</h2>

    Nome: {nome}<br>
    E-mail: {email}<br>
    Telefone: {telefone}<br>
    CPF: {cpf}<br>
    Cidade: {cidade}<br>
    Estado: {estado}<br>
    Curso: {curso}<br>
    Idade: {idade}
    """

if __name__ == '__main__':
    app.run(debug=True)