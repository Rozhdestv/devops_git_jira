"""
TaskFlow Academic - Sistema de Gestión de Tareas
Aplicación Flask simple para demostración DevOps
"""
from flask import Flask, render_template, request, redirect, url_for
from datetime import datetime

app = Flask(__name__)

# Base de datos en memoria (simulación)
tasks = [
    {"id": 1, "title": "Estudiar para examen de DevOps", "completed": False, "date": "2025-01-15"},
    {"id": 2, "title": "Entregar proyecto de software", "completed": True, "date": "2025-01-10"},
]

@app.route('/')
def index():
    """Página principal - Lista de tareas"""
    pending = [t for t in tasks if not t['completed']]
    completed = [t for t in tasks if t['completed']]
    return render_template('index.html', 
                         pending_tasks=pending, 
                         completed_tasks=completed,
                         total=len(tasks))

if __name__ == '__main__':
    print("🚀 TaskFlow Academic iniciado en http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)