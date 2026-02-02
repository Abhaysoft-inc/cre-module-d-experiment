from flask import Blueprint, jsonify
import json
import os

bp = Blueprint('review', __name__)

@bp.route('/')
def index():
    return jsonify({"message": "Review module is working"})

@bp.route('/flagged')
def get_flagged_items():
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'sample_data', 'flagged_items.json')
    try:
        with open(data_path, 'r') as f:
            data = json.load(f)
        return jsonify(data)
    except FileNotFoundError:
        return jsonify({"error": "Flagged items not found"}), 404
