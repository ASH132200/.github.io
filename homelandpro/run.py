from app import create_app

app = create_app()

if __name__ == '__main__':
    print("=" * 50)
    print("家乡信息展示系统 - 安全版本")
    print("访问地址：http://127.0.0.1:5000")
    print("=" * 50)
    
    app.run(debug=True, port=5000)