from flask import Blueprint, jsonify
from app.models.GDP import GDP
from app.utils import read_data
import logging

gdp_bp = Blueprint('gdp', __name__)

@gdp_bp.route('/gdp', methods=['GET'])
def get_gdp():
    try:
        data = read_data()
        if 'gdp' not in data:
            logging.error('GDP数据不存在')
            return jsonify([]), 500
        
        gdp_list = [GDP(**item) for item in data['gdp']]
        result = [gdp.to_dict() for gdp in gdp_list]
        logging.info(f'成功返回GDP数据，共{len(result)}条')
        return jsonify(result)
    except Exception as e:
        logging.error(f'获取GDP数据失败: {str(e)}')
        return jsonify([]), 500