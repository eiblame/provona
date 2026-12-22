def validar_livro(titulo_texto, autor_texto):
    """Recebe dois textos. Devolve (dados, None) ou (None, mensagem)."""
    titulo = (titulo_texto or "").strip()
    autor=(autor_texto or "").strip()
    if not titulo:
        return None, "corrija o titulo"
    if not autor:
        return None, "corrija o autor"
    livro ={
        "titulo": titulo, "autor": autor
    }
    return livro, None
