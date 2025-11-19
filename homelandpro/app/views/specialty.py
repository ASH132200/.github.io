from flask import Blueprint, jsonify
from app.models.Specialty import Specialty
from app.utils import read_data
from app.decorators import api_login_required

specialty_bp = Blueprint('specialty', __name__)

@specialty_bp.route('/specialties', methods=['GET'])
@api_login_required
def get_specialties():
    data = read_data()
    specialties = [Specialty(**item) for item in data['specialties']]
    return jsonify([specialty.to_dict() for specialty in specialties])