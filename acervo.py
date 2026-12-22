from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from sqlalchemy import select

from auth import login_obrigatorio
from database import Sessao
from models import Livro
from processamento import validar_livro


acervo_bp = Blueprint("acervo", __name__)


def livros_do_usuario(usuario_id):
    """Devolve os livros do usuário, em ordem alfabética de título."""
    with Sessao() as sessao:
        return sessao.scalars(
            select(Livro)
            .where(Livro.usuario_id == usuario_id)
            .order_by(Livro.titulo)
        ).all()


@acervo_bp.route("/estante", methods=["GET", "POST"])
@login_obrigatorio
def estante():
    if request.method == "POST":
        titulo = request.form.get("titulo", "")
        autor = request.form.get("autor", "")
        dados, erro= validar_livro(titulo,autor)
        if erro:
            return render_template("estante.html", livros=livros_do_usuario(session.get("usuario_id")), erro=erro
            return redirect(url_for("acervo.estante"))
        with Sessao() as sessao:
            livronovo = Livro(titulo=dados["titulo"], autor=dados["autor"], usuario_id=session["usuario_id"])
            sessao.add(livronovo)
        flash("livro adicionado")
        return redirect(url_for(acervo_bp))


    livros = livros_do_usuario(session.get("usuario_id"))
    return render_template("estante.html", livros=livros)