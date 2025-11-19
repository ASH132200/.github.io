from flask import Blueprint, jsonify
from app.models.Attraction import Attraction
from app.utils import read_data
from app.decorators import api_login_required

attraction_bp = Blueprint('attraction', __name__)

@attraction_bp.route('/attractions', methods=['GET'])
@api_login_required
def get_attractions():
    data = read_data()
    attractions = [Attraction(**item) for item in data['attractions']]
    return jsonify([attraction.to_dict() for attraction in attractions])