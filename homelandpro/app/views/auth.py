from flask import Blueprint, request, jsonify, session, redirect, url_for
from app.utils import read_data

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/login', methods=['POST'])
def login():
    data = read_data()
    request_data = request.get_json()
    
    username = request_data.get('username', '').strip()
    password = request_data.get('password', '').strip()
    
    if not username or not password:
        return jsonify({'status': 'error', 'message': '用户名和密码不能为空'})
    
    for user in data['users']:
        if user.get('username') == username and user.get('password') == password:
            # 登录成功，设置session
            session['logged_in'] = True
            session['username'] = username
            return jsonify({'status': 'success', 'message': '登录成功'})
    
    return jsonify({'status': 'error', 'message': '用户名或密码错误'})

@auth_bp.route('/logout', methods=['POST'])
def logout():
    # 清除session
    session.pop('logged_in', None)
    session.pop('username', None)
    return jsonify({'status': 'success', 'message': '已退出登录'})

@auth_bp.route('/check_auth', methods=['GET'])
def check_auth():
    # 检查登录状态
    if session.get('logged_in'):
        return jsonify({'status': 'success', 'username': session.get('username')})
    else:
        return jsonify({'status': 'error', 'message': '未登录'})