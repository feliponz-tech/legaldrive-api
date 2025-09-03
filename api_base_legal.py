
from flask import Flask, jsonify
import json

app = Flask(__name__)

with open("base_legal_app_ampliada.json", "r", encoding="utf-8") as f:
    base_legal = json.load(f)

@app.route("/api/articulos")
def get_articulos():
    return jsonify(base_legal.get("articulos_reglamento", []))

@app.route("/api/infracciones")
def get_infracciones():
    return jsonify(base_legal.get("infracciones", []))

@app.route("/api/protocolos")
def get_protocolos():
    return jsonify(base_legal.get("protocolos_intervencion", {}))

@app.route("/api/derechos")
def get_derechos():
    return jsonify(base_legal.get("derechos_conductor", []))

@app.route("/api/documentos")
def get_documentos():
    return jsonify(base_legal.get("documentos_obligatorios", []))

if __name__ == "__main__":
    app.run(debug=True)
