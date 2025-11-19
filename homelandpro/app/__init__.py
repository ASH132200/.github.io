from flask import Flask
from flask_cors import CORS

def create_app():
    app = Flask(__name__)
    app.secret_key = 'hometown-secret-key-123'  # 用于session加密
    CORS(app)
    
    print("正在创建Flask应用...")
    
    # 注册蓝图
    try:
        from app.views.attraction import attraction_bp
        app.register_blueprint(attraction_bp, url_prefix='/api')
        print("✓ attraction蓝图注册成功")
    except Exception as e:
        print(f"✗ attraction蓝图注册失败: {e}")
    
    try:
        from app.views.specialty import specialty_bp
        app.register_blueprint(specialty_bp, url_prefix='/api')
        print("✓ specialty蓝图注册成功")
    except Exception as e:
        print(f"✗ specialty蓝图注册失败: {e}")
    
    try:
        from app.views.gdp import gdp_bp
        app.register_blueprint(gdp_bp, url_prefix='/api')
        print("✓ gdp蓝图注册成功")
    except Exception as e:
        print(f"✗ gdp蓝图注册失败: {e}")
    
    try:
        from app.views.auth import auth_bp
        app.register_blueprint(auth_bp, url_prefix='/api')
        print("✓ auth蓝图注册成功")
    except Exception as e:
        print(f"✗ auth蓝图注册失败: {e}")
    
    try:
        from app.views.pages import pages_bp
        app.register_blueprint(pages_bp)
        print("✓ pages蓝图注册成功")
    except Exception as e:
        print(f"✗ pages蓝图注册失败: {e}")
    
    # 注册admin蓝图
    try:
        from app.views.admin import admin_bp
        app.register_blueprint(admin_bp, url_prefix='/api')
        print("✓ admin蓝图注册成功")
    except Exception as e:
        print(f"✗ admin蓝图注册失败: {e}")
    
    return app