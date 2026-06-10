from flask import Flask, jsonify, request

app = Flask(__name__)
@app.route('/')
def inicio():
    return jsonify({
        "mensaje": "API REST de Películas",
        "autor": "Tu Nombre",
        "version": "1.0"
    })

# Base de datos temporal
peliculas = [
    {
        "id": 1,
        "titulo": "Avatar",
        "genero": "Ciencia Ficcion",
        "calificacion": 9
    },
    {
        "id": 2,
        "titulo": "Titanic",
        "genero": "Drama",
        "calificacion": 8
    },
     {
        "id": 3,
        "titulo": "Avengers Endgame",
        "genero": "Accion",
        "calificacion": 10
    },
    {
        "id": 4,
        "titulo": "Interestelar",
        "genero": "Ciencia Ficcion",
        "calificacion": 9
    },
    {
        "id": 5,
        "titulo": "El Rey Leon",
        "genero": "Animacion",
        "calificacion": 8
    }
]

# Obtener todas las películas
@app.route('/peliculas', methods=['GET'])
def obtener_peliculas():
    return jsonify(peliculas)

# Obtener una película por ID
@app.route('/peliculas/<int:id>', methods=['GET'])
def obtener_pelicula(id):
    pelicula = next((p for p in peliculas if p["id"] == id), None)

    if pelicula:
        return jsonify(pelicula)

    return jsonify({"mensaje": "Película no encontrada"}), 404

# Agregar película
@app.route('/peliculas', methods=['POST'])
def agregar_pelicula():

    nueva_pelicula = request.get_json()

    peliculas.append(nueva_pelicula)

    return jsonify({
        "mensaje": "Película agregada correctamente",
        "pelicula": nueva_pelicula
    }), 201

# Actualizar película
@app.route('/peliculas/<int:id>', methods=['PUT'])
def actualizar_pelicula(id):

    pelicula = next((p for p in peliculas if p["id"] == id), None)

    if not pelicula:
        return jsonify({"mensaje": "Película no encontrada"}), 404

    datos = request.get_json()

    pelicula["titulo"] = datos["titulo"]
    pelicula["genero"] = datos["genero"]
    pelicula["calificacion"] = datos["calificacion"]

    return jsonify({
        "mensaje": "Película actualizada",
        "pelicula": pelicula
    })

# Eliminar película
@app.route('/peliculas/<int:id>', methods=['DELETE'])
def eliminar_pelicula(id):

    pelicula = next((p for p in peliculas if p["id"] == id), None)

    if not pelicula:
        return jsonify({"mensaje": "Película no encontrada"}), 404

    peliculas.remove(pelicula)

    return jsonify({
        "mensaje": "Película eliminada"
    })

if __name__ == '__main__':
    app.run(debug=True)