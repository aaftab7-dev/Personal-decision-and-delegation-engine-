from flask import Blueprint, jsonify, request
from database.db import get_task, get_all_members, save_delegation, get_delegation_history
from engine.decision_engine import rank_members

delegation_bp = Blueprint('delegation', __name__)

@delegation_bp.route('/api/delegate/<int:task_id>', methods=['GET'])
def delegate(task_id):
    task = get_task(task_id)
    if not task:
        return jsonify({'error': 'Task not found'}), 404
    members = get_all_members()
    if not members:
        return jsonify({'error': 'No team members found'}), 400
    ranked = rank_members(members, task)
    return jsonify({'task': task, 'ranked_members': ranked})

@delegation_bp.route('/api/delegate/confirm', methods=['POST'])
def confirm_delegation():
    d = request.json
    try:
        save_delegation(
            int(d['task_id']), int(d['member_id']),
            float(d['score']), d.get('rationale', '')
        )
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@delegation_bp.route('/api/history', methods=['GET'])
def history():
    return jsonify(get_delegation_history())

@delegation_bp.route('/api/stats', methods=['GET'])
def stats():
    from database.db import get_all_tasks
    members = get_all_members()
    tasks = get_all_tasks()
    history = get_delegation_history()

    delegated = sum(1 for t in tasks if t['status'] == 'delegated')
    pending = sum(1 for t in tasks if t['status'] == 'pending')
    avg_score = round(
        sum(h['delegation_score'] for h in history) / len(history), 1
    ) if history else 0

    member_load = sorted(
        [{'name': m['name'], 'workload': m['current_workload']} for m in members],
        key=lambda x: x['workload'], reverse=True
    )

    return jsonify({
        'total_members': len(members),
        'total_tasks': len(tasks),
        'delegated_tasks': delegated,
        'pending_tasks': pending,
        'avg_delegation_score': avg_score,
        'member_load': member_load,
    })