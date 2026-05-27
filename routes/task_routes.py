from flask import Blueprint, jsonify, request
from database.db import add_task, get_all_tasks, get_task, delete_task

task_bp = Blueprint('tasks', __name__)

@task_bp.route('/api/tasks', methods=['GET'])
def get_tasks():
    return jsonify(get_all_tasks())

@task_bp.route('/api/tasks', methods=['POST'])
def create_task():
    d = request.json
    try:
        task_id = add_task(
            d['title'], d.get('description', ''),
            int(d['urgency']), int(d['importance']),
            int(d['risk_level']), d.get('required_skill', '')
        )
        return jsonify({'success': True, 'id': task_id}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@task_bp.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def remove_task(task_id):
    delete_task(task_id)
    return jsonify({'success': True})