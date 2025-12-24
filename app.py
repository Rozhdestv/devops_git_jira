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

@app.route('/add', methods=['POST'])
def add_task():
    """Agregar nueva tarea"""
    title = request.form.get('title')
    date = request.form.get('date')
    
    if title:
        new_id = max([t['id'] for t in tasks], default=0) + 1
        new_task = {
            "id": new_id,
            "title": title,
            "completed": False,
            "date": date
        }
        tasks.append(new_task)
    
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    """Marcar tarea como completada con validación"""
    task_found = False

    for task in tasks:
        if task['id'] == task_id:
            task_found = True

            #  Validación: evitar marcar dos veces
            if not task['completed']:
                task['completed'] = True
                task['completed_at'] = datetime.now().strftime("%Y-%m-%d %H:%M")
            break

    #  Validación: si no existe la tarea, no hacer nada
    if not task_found:
        print(f"⚠️ Tarea con id {task_id} no encontrada")

    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
def delete_task(task_id):
    """Eliminar tarea con validación básica"""
    global tasks

    #  Validación: verificar si la tarea existe
    task_exists = any(t['id'] == task_id for t in tasks)

    if task_exists:
        tasks = [t for t in tasks if t['id'] != task_id]
    else:
        print(f"⚠️ Intento de eliminar tarea inexistente: {task_id}")

    return redirect(url_for('index'))


if __name__ == '__main__':
    print("🚀 TaskFlow Academic iniciado en http://localhost:5000")
    app.run(debug=True, host='0.0.0.0', port=5000)