from flask import Blueprint, jsonify, request
from database.db import add_member, get_all_members, update_member, delete_member

member_bp = Blueprint('members', __name__)

@member_bp.route('/api/members', methods=['GET'])
def get_members():
    return jsonify(get_all_members())

@member_bp.route('/api/members', methods=['POST'])
def create_member():
    d = request.json
    try:
        member_id = add_member(
            d['name'], d['role'],
            int(d['skill_level']), int(d['reliability']),
            int(d['current_workload']), d.get('expertise_tags', '')
        )
        return jsonify({'success': True, 'id': member_id}), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@member_bp.route('/api/members/<int:member_id>', methods=['PUT'])
def edit_member(member_id):
    d = request.json
    try:
        update_member(
            member_id, d['name'], d['role'],
            int(d['skill_level']), int(d['reliability']),
            int(d['current_workload']), d.get('expertise_tags', '')
        )
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400

@member_bp.route('/api/members/<int:member_id>', methods=['DELETE'])
def remove_member(member_id):
    delete_member(member_id)
    return jsonify({'success': True})