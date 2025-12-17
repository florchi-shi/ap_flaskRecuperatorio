from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template(
        "index.html",
        titulo="Recetas Muy Ricas",
        subtitulo="Ñoquis de papa",
        receta="Hacer ñoquis de papa es una tarea que requiere tiempo y paciencia, pero el resultado vale cada minuto invertido. La preparación comienza cocinando las papas hasta que estén tiernas y fáciles de triturar. Luego, se mezclan con harina y huevo para formar una masa suave que se corta en pequeños trozos y se cuece hasta que floten en el agua",
        titulo2="preparar la masa",
        receta2="Pela las papas y pásalas por un prensapapas o tritúralas bien. Coloca el puré de papas en una superficie de trabajo enharinada y deja que se enfríe un poco.",
    )

if __name__ == "__main__":
    app.run(debug=True)
