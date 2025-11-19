import json
import os

def read_data():
    """读取数据文件"""
    try:
        base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
        data_file = os.path.join(base_dir, 'static', 'mydata.js')
        
        with open(data_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        data = {}
        variables = ['attractions', 'specialties', 'gdp', 'users']
        for var in variables:
            try:
                if f'var {var} = ' in content:
                    var_str = content.split(f'var {var} = ')[1].split(';')[0].strip()
                    data[var] = json.loads(var_str)
                else:
                    data[var] = []
                    print(f"警告: 未找到 {var} 数据")
            except Exception as e:
                print(f"解析 {var} 数据时出错: {e}")
                data[var] = []
        
        # 读取山东省市级行政规划数据
        try:
            admin_file = os.path.join(base_dir, 'static', 'shandong_admin.json')
            print(f"尝试读取行政规划数据文件: {admin_file}")
            if os.path.exists(admin_file):
                file_size = os.path.getsize(admin_file) / 1024
                print(f"文件存在，大小: {file_size:.2f} KB")
                with open(admin_file, 'r', encoding='utf-8') as f:
                    admin_data = json.load(f)
                
                # 打印数据类型和结构信息
                print(f"行政规划数据类型: {type(admin_data)}")
                
                # 处理不同的数据结构
                if isinstance(admin_data, list):
                    data['shandong_admin'] = admin_data
                    print(f"成功读取行政规划数据，列表长度: {len(admin_data)}")
                elif isinstance(admin_data, dict):
                    # 检查是否有features字段（GeoJSON格式）
                    if 'features' in admin_data and isinstance(admin_data['features'], list):
                        data['shandong_admin'] = admin_data['features']
                        print(f"GeoJSON格式，features列表长度: {len(admin_data['features'])}")
                    else:
                        data['shandong_admin'] = [admin_data]
                        print(f"字典格式，作为单个元素添加到列表")
                else:
                    data['shandong_admin'] = []
                    print(f"未知数据格式: {type(admin_data)}")
                    
                # 如果有数据，打印第一条记录的结构摘要
                if data['shandong_admin']:
                    first_item = data['shandong_admin'][0]
                    print(f"第一条记录类型: {type(first_item)}")
                    print(f"第一条记录键: {list(first_item.keys()) if isinstance(first_item, dict) else 'N/A'}")
            else:
                data['shandong_admin'] = []
                print("警告: 未找到 shandong_admin.json 文件")
        except json.JSONDecodeError as e:
            print(f"JSON解析错误: {e}")
            data['shandong_admin'] = []
        except Exception as e:
            print(f"读取行政规划数据时出错: {str(e)}")
            data['shandong_admin'] = []
        
        return data
    except Exception as e:
        print(f"读取文件错误: {e}")
        return {'attractions': [], 'specialties': [], 'gdp': [], 'users': [], 'shandong_admin': []}