import sqlite3
from datetime import datetime
from flask import Flask, render_template, request


app = Flask(__name__)

def conectar_banco():
    conexao = sqlite3.connect("atendimentos.db")
    conexao.row_factory = sqlite3.Row
    return conexao

def criar_tabela():

    conexao = conectar_banco()

    conexao.execute("""
        CREATE TABLE IF NOT EXISTS atendimentos (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            nome_aluno TEXT NOT NULL,
            matricula TEXT NOT NULL,
            numero_pc INTEGER NOT NULL,
            curso TEXT NOT NULL,

            funcionario TEXT NOT NULL,
            hora_inicio TEXT NOT NULL,
            hora_fim TEXT,

            data_registro TEXT NOT NULL

        )
    """)

    conexao.commit()
    conexao.close()

@app.route("/")
def inicio():
    return render_template("index.html")


@app.route("/novo-atendimento")
def novo_atendimento():
    return render_template("registro.html")

@app.route("/historico")
def historico():

    conexao = conectar_banco()

    registros = conexao.execute("""
        SELECT *
        FROM atendimentos
        ORDER BY id DESC
    """).fetchall()

    conexao.close()

    return render_template(
        "historico.html",
        registros=registros
    )



@app.route("/salvar-atendimento", methods=["POST"])

@app.route("/salvar-atendimento", methods=["POST"])
def salvar_atendimento():

    nome = request.form["nome_aluno"]
    matricula = request.form["matricula"]
    numero_pc = request.form["numero_pc"]
    curso = request.form["curso"]

    funcionario = request.form["funcionario"]
    hora_inicio = request.form["hora_inicio"]
    hora_fim = request.form["hora_fim"]

    data_registro = datetime.now().strftime("%d/%m/%Y")

    conexao = conectar_banco()

    conexao.execute("""
        INSERT INTO atendimentos (
            nome_aluno,
            matricula,
            numero_pc,
            curso,
            funcionario,
            hora_inicio,
            hora_fim,
            data_registro
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        nome,
        matricula,
        numero_pc,
        curso,
        funcionario,
        hora_inicio,
        hora_fim,
        data_registro
    ))

    conexao.commit()
    conexao.close()

    return """
        <h1>Atendimento salvo com sucesso!</h1>
        <a href="/novo-atendimento">Cadastrar outro atendimento</a>
        <br>
        <a href="/">Voltar ao painel</a>
    """


@app.route("/editar-atendimento/<int:id>", methods=["GET", "POST"])

@app.route("/editar-atendimento/<int:id>", methods=["GET", "POST"])
def editar_atendimento(id):

    conexao = conectar_banco()

    if request.method == "POST":

        nome = request.form["nome_aluno"]
        matricula = request.form["matricula"]
        numero_pc = request.form["numero_pc"]
        curso = request.form["curso"]

        hora_inicio = request.form["hora_inicio"]
        hora_fim = request.form["hora_fim"]

        conexao.execute("""
            UPDATE atendimentos
            SET nome_aluno = ?,
                matricula = ?,
                numero_pc = ?,
                curso = ?,
                hora_inicio = ?,
                hora_fim = ?
            WHERE id = ?
        """, (
            nome,
            matricula,
            numero_pc,
            curso,
            hora_inicio,
            hora_fim,
            id
        ))

        conexao.commit()
        conexao.close()

        return """
            <h1>Registro atualizado com sucesso!</h1>
            <a href="/historico">Voltar ao histórico</a>
        """

    registro = conexao.execute("""
        SELECT * FROM atendimentos
        WHERE id = ?
    """, (id,)).fetchone()

    conexao.close()

    if registro is None:
        return "Atendimento não encontrado", 404

    return render_template(
        "editar.html",
        registro=registro
    )





criar_tabela()

if __name__ == "__main__":
    app.run(debug=True)
