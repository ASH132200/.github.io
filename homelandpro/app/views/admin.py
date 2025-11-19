from flask import Blueprint, jsonify
from app.utils import read_data
from app.decorators import api_login_required

admin_bp = Blueprint('admin', __name__)

@admin_bp.route('/shandong_admin', methods=['GET'])
@api_login_required
def get_shandong_admin():
    """获取山东省市级行政规划数据"""
    data = read_data()
    return jsonify(data.get('shandong_admin', []))