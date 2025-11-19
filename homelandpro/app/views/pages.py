from flask import Blueprint, session, redirect, url_for, jsonify
from app.utils import read_data
from app.decorators import login_required, api_login_required

pages_bp = Blueprint('pages', __name__)

@pages_bp.route('/')
@login_required
def index():
    # 直接返回index.html内容，而不是依赖静态文件服务
    import os
    # 使用绝对路径读取index.html文件
    index_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), 'static', 'index.html')
    try:
        with open(index_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        return html_content, 200, {'Content-Type': 'text/html; charset=utf-8'}
    except Exception as e:
        # 如果文件读取失败，返回错误信息
        return f"无法读取index.html文件: {str(e)}", 500

# 用户信息API端点，用于静态index.html获取当前登录用户信息
@pages_bp.route('/api/user-info')
@api_login_required
def user_info():
    return jsonify({
        'status': 'success',
        'username': session.get('username', '')
    })

@pages_bp.route('/attractions')
@login_required
def attractions_page():
    data = read_data()
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>家乡景点</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .attraction { border: 1px solid #ddd; margin: 10px 0; padding: 15px; border-radius: 5px; }
            .nav-links { margin-bottom: 20px; }
            .nav-links a { display: inline-block; margin-right: 10px; padding: 5px 10px; background: #007bff; color: white; text-decoration: none; border-radius: 3px; }
            .user-info { float: right; background: #28a745; padding: 5px 10px; border-radius: 3px; color: white; }
            .logout-btn { background: #dc3545 !important; }
        </style>
    </head>
    <body>
        <div class="nav-links">
            <a href="/">首页</a>
            <a href="/map">🗺️ 查看地图</a>
            <span class="user-info">欢迎，''' + session.get('username', '用户') + '''</span>
            <button class="logout-btn" onclick="logout()" style="padding: 5px 10px; background: #dc3545; color: white; border: none; border-radius: 3px; cursor: pointer; margin-left: 10px;">退出登录</button>
        </div>
        <h1>家乡景点</h1>
        <div id="attractions-container">
    '''
    
    if data['attractions']:
        for item in data['attractions']:
            html += f'''
            <div class="attraction">
                <h3>{item.get('name', '未知景点')}</h3>
                <p>{item.get('description', '暂无描述')}</p>
                <p><strong>经纬度:</strong> {item.get('longitude', 'N/A')}, {item.get('latitude', 'N/A')}</p>
            </div>
            '''
    else:
        html += '<p>暂无景点数据</p>'
    
    html += '''
        </div>
        
        <script>
            function logout() {
                fetch('/api/logout', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.status === 'success') {
                        window.location.href = '/login';
                    }
                })
                .catch(error => {
                    console.error('退出登录失败:', error);
                });
            }
        </script>
    </body>
    </html>
    '''
    return html

@pages_bp.route('/specialties')
@login_required
def specialties_page():
    data = read_data()
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>家乡特产</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .specialty { border: 1px solid #ddd; margin: 10px 0; padding: 15px; border-radius: 5px; }
            .nav-links { margin-bottom: 20px; }
            .nav-links a { display: inline-block; margin-right: 10px; padding: 5px 10px; background: #007bff; color: white; text-decoration: none; border-radius: 3px; }
            .user-info { float: right; background: #28a745; padding: 5px 10px; border-radius: 3px; color: white; }
            .logout-btn { background: #dc3545 !important; }
        </style>
    </head>
    <body>
        <div class="nav-links">
            <a href="/">首页</a>
            <a href="/map">🗺️ 查看地图</a>
            <span class="user-info">欢迎，''' + session.get('username', '用户') + '''</span>
            <button class="logout-btn" onclick="logout()" style="padding: 5px 10px; background: #dc3545; color: white; border: none; border-radius: 3px; cursor: pointer; margin-left: 10px;">退出登录</button>
        </div>
        <h1>家乡特产</h1>
        <div id="specialties-container">
    '''
    
    if data['specialties']:
        for item in data['specialties']:
            html += f'''
            <div class="specialty">
                <h3>{item.get('name', '未知特产')}</h3>
                <p><strong>类型:</strong> {item.get('type', '未知类型')}</p>
                <p>{item.get('description', '暂无描述')}</p>
                <p><strong>经纬度:</strong> {item.get('longitude', 'N/A')}, {item.get('latitude', 'N/A')}</p>
            </div>
            '''
    else:
        html += '<p>暂无特产数据</p>'
    
    html += '''
        </div>
        
        <script>
            function logout() {
                fetch('/api/logout', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.status === 'success') {
                        window.location.href = '/login';
                    }
                })
                .catch(error => {
                    console.error('退出登录失败:', error);
                });
            }
        </script>
    </body>
    </html>
    '''
    return html

@pages_bp.route('/gdp')
@login_required
def gdp_page():
    data = read_data()
    html = '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>经济数据</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 40px; }
            .gdp-item { border: 1px solid #ddd; margin: 10px 0; padding: 15px; border-radius: 5px; }
            .nav-links { margin-bottom: 20px; }
            .nav-links a { display: inline-block; margin-right: 10px; padding: 5px 10px; background: #007bff; color: white; text-decoration: none; border-radius: 3px; }
            .user-info { float: right; background: #28a745; padding: 5px 10px; border-radius: 3px; color: white; }
            .logout-btn { background: #dc3545 !important; }
        </style>
    </head>
    <body>
        <div class="nav-links">
            <a href="/">首页</a>
            <a href="/map">🗺️ 查看地图</a>
            <span class="user-info">欢迎，''' + session.get('username', '用户') + '''</span>
            <button class="logout-btn" onclick="logout()" style="padding: 5px 10px; background: #dc3545; color: white; border: none; border-radius: 3px; cursor: pointer; margin-left: 10px;">退出登录</button>
        </div>
        <h1>家乡经济数据</h1>
        <div id="gdp-container">
    '''
    
    if data['gdp']:
        for item in data['gdp']:
            html += f'''
            <div class="gdp-item">
                <h3>{item.get('region', '未知地区')}</h3>
                <p><strong>人口:</strong> {item.get('population', 'N/A')} 万</p>
                <p><strong>GDP:</strong> {item.get('gdp', 'N/A')} 亿元</p>
                <p><strong>增长率:</strong> {item.get('growth_rate', 'N/A')}</p>
            </div>
            '''
    else:
        html += '<p>暂无经济数据</p>'
    
    html += '''
        </div>
        
        <script>
            function logout() {
                fetch('/api/logout', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.status === 'success') {
                        window.location.href = '/login';
                    }
                })
                .catch(error => {
                    console.error('退出登录失败:', error);
                });
            }
        </script>
    </body>
    </html>
    '''
    return html

@pages_bp.route('/map')
@login_required
def map_page():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>家乡地图 - 景点特产分布</title>
        <style>
            html, body, #viewDiv {
                padding: 0;
                margin: 0;
                height: 100%;
                width: 100%;
            }
            .menu-bar {
                position: absolute;
                top: 15px;
                left: 15px;
                z-index: 100;
                background: white;
                padding: 10px;
                border-radius: 5px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.2);
            }
            .menu-bar a {
                display: inline-block;
                margin: 0 10px;
                padding: 5px 10px;
                background: #007bff;
                color: white;
                text-decoration: none;
                border-radius: 3px;
            }
            .user-info {
                position: absolute;
                top: 15px;
                right: 15px;
                z-index: 100;
                background: #28a745;
                padding: 5px 10px;
                border-radius: 3px;
                color: white;
            }
            .logout-btn {
                position: absolute;
                top: 15px;
                right: 120px;
                z-index: 100;
                padding: 5px 10px;
                background: #dc3545;
                color: white;
                border: none;
                border-radius: 3px;
                cursor: pointer;
            }
            .legend {
                position: absolute;
                bottom: 15px;
                left: 15px;
                z-index: 100;
                background: white;
                padding: 10px;
                border-radius: 5px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.2);
            }
            .legend-item {
                display: flex;
                align-items: center;
                margin: 5px 0;
            }
            .legend-color {
                width: 20px;
                height: 20px;
                margin-right: 8px;
                border-radius: 50%;
            }
        </style>
        <!-- 引入GeoScene地图SDK样式和脚本 -->
        <link rel="stylesheet" href="https://js.geoscene.cn/4.29/geoscene/themes/light/main.css">
        <script src="https://js.geoscene.cn/4.29/"></script>
    </head>
    <body>
        <!-- 菜单栏 -->
        <div class="menu-bar">
            <a href="/">首页</a>
            <a href="/attractions">景点列表</a>
            <a href="/specialties">特产列表</a>
            <a href="/map">地图视图</a>
        </div>

        <!-- 用户信息和退出按钮 -->
        <span class="user-info">欢迎，''' + session.get('username', '用户') + '''</span>
        <button class="logout-btn" onclick="logout()">退出登录</button>

        <!-- 地图容器 -->
        <div id="viewDiv"></div>

        <!-- 图例 -->
            <div class="legend">
                <h4>图例</h4>
                <div class="legend-item">
                    <div class="legend-color" style="background-color: rgb(226, 119, 40);"></div>
                    <span>景点位置</span>
                </div>
                <div class="legend-item">
                    <div class="legend-color" style="background-color: rgb(56, 168, 0);"></div>
                    <span>特产位置</span>
                </div>
                <div class="legend-item">
                    <div class="legend-color" style="background-color: rgba(135, 206, 250, 0.5); border: 1px solid rgb(70, 130, 180); border-radius: 0;"></div>
                    <span>行政区域</span>
                </div>
            </div>

        <script>
            function logout() {
                fetch('/api/logout', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    }
                })
                .then(response => response.json())
                .then(data => {
                    if (data.status === 'success') {
                        window.location.href = '/login';
                    }
                })
                .catch(error => {
                    console.error('退出登录失败:', error);
                });
            }

            require([
                "geoscene/Map",
                "geoscene/views/MapView",
                "geoscene/Graphic",
                "geoscene/layers/GraphicsLayer",
                "geoscene/symbols/SimpleMarkerSymbol",
                "geoscene/symbols/SimpleLineSymbol",
                "geoscene/symbols/SimpleFillSymbol",
                "geoscene/PopupTemplate"
            ], function (
                Map, MapView, Graphic, GraphicsLayer,
                SimpleMarkerSymbol, SimpleLineSymbol, SimpleFillSymbol, PopupTemplate
            ) {
                // 1. 创建地图实例
                const map = new Map({
                    basemap: "tianditu-vector"
                });

                // 2. 创建地图视图（以山东为中心）
                const view = new MapView({
                    map: map,
                    center: [117.0, 36.65], // 山东省大致中心
                    zoom: 8,
                    container: "viewDiv"
                });

                // 3. 创建图形图层
                const attractionsLayer = new GraphicsLayer();
                const specialtiesLayer = new GraphicsLayer();
                const adminRegionsLayer = new GraphicsLayer(); // 行政规划图层
                map.add(adminRegionsLayer); // 先添加行政规划图层
                map.add(attractionsLayer);
                map.add(specialtiesLayer);

                // 4. 定义符号样式
                const attractionSymbol = new SimpleMarkerSymbol({
                    color: [226, 119, 40],  // 橙色
                    outline: {
                        color: [255, 255, 255],
                        width: 1
                    }
                });

                const specialtySymbol = new SimpleMarkerSymbol({
                    color: [56, 168, 0],    // 绿色
                    outline: {
                        color: [255, 255, 255],
                        width: 1
                    }
                });
                
                // 行政规划面符号
                const adminRegionSymbol = new SimpleFillSymbol({
                    color: [135, 206, 250, 0.2],  // 浅蓝色半透明
                    outline: {
                        color: [70, 130, 180],
                        width: 1
                    }
                });

                // 5. 定义弹窗模板
                const attractionPopupTemplate = new PopupTemplate({
                    title: "{name}",
                    content: "{description}"
                });

                const specialtyPopupTemplate = new PopupTemplate({
                    title: "{name}",
                    content: "类型: {type}<br>{description}"
                });
                
                // 行政规划弹窗模板，从图形对象attributes中获取数据
                const adminRegionPopupTemplate = new PopupTemplate({
                    title: "地区信息",
                    content: "地区: {region}<br>" +
                             "人口: {population} 万<br>" +
                             "GDP: {gdp} 亿元<br>" +
                             "增长率: {growth_rate}"
                });

                // 6. 加载景点数据并添加到地图
                fetch('/api/attractions')
                    .then(response => response.json())
                    .then(attractions => {
                        attractions.forEach(attraction => {
                            const point = {
                                type: "point",
                                longitude: attraction.longitude,
                                latitude: attraction.latitude
                            };

                            const graphic = new Graphic({
                                geometry: point,
                                symbol: attractionSymbol,
                                attributes: {
                                    name: attraction.name,
                                    description: attraction.description
                                },
                                popupTemplate: attractionPopupTemplate
                            });

                            attractionsLayer.add(graphic);
                        });
                    })
                    .catch(error => console.error('加载景点数据失败:', error));

                // 7. 加载GDP数据
                let gdpArray = [];
                fetch('/api/gdp')
                    .then(response => {
                        console.log('GDP API响应状态:', response.status);
                        if (!response.ok) {
                            throw new Error(`GDP数据请求失败: ${response.status}`);
                        }
                        return response.json();
                    })
                    .then(data => {
                        gdpArray = Array.isArray(data) ? data : [];
                        console.log('GDP数据加载成功:', gdpArray.length, '条记录');
                        console.log('GDP数据详情:', gdpArray);
                        // 显示GDP数据中的第一条记录，确认数据结构
                        if (gdpArray.length > 0) {
                            console.log('GDP数据示例结构:', gdpArray[0]);
                            console.log('GDP数据字段:', Object.keys(gdpArray[0]));
                        }
                        
                        // 8. 加载行政规划数据并添加到地图
                        console.log('开始加载行政规划数据...');
                        return fetch('/api/shandong_admin');
                    })
                    .then(response => {
                        console.log('API响应状态:', response.status);
                        if (!response.ok) {
                            throw new Error(`HTTP error! status: ${response.status}`);
                        }
                        return response.json();
                    })
                    .then(data => {
                        console.log('行政规划原始数据类型:', typeof data);
                        console.log('行政规划原始数据:', data);
                          
                        // 确保adminRegions是数组
                        let adminRegions = [];
                        if (Array.isArray(data)) {
                            console.log('数据本身是数组');
                            adminRegions = data;
                        } else if (data.data && Array.isArray(data.data)) {
                            console.log('数据包含data数组字段');
                            adminRegions = data.data;
                        } else if (data.shandong_admin && Array.isArray(data.shandong_admin)) {
                            console.log('数据包含shandong_admin数组字段');
                            adminRegions = data.shandong_admin;
                        }
                          
                        console.log('行政规划数据处理后:', adminRegions);
                        console.log('行政规划数据加载成功:', adminRegions.length);
                          
                        adminRegions.forEach((region, index) => {
                            console.log(`处理第${index+1}条数据:`, region);
                             
                            // 根据数据格式处理几何信息
                            let geometry = null;
                             
                            try {
                                // 获取名称字段，尝试多种可能的字段名
                                const name = region.name || 
                                            region.properties?.name || 
                                            region.properties?.NAME || 
                                            region.properties?.ename || 
                                            region.properties?.label || 
                                            `地区${index+1}`;
                                 
                                console.log(`数据${index+1} 使用名称: ${name}`);
                                 
                                // 检查是否有geometry字段（GeoJSON标准格式）
                                if (region.geometry && region.geometry.type) {
                                    console.log(`数据${index+1} 有geometry字段，类型: ${region.geometry.type}`);
                                     
                                    // 提取所有环（rings）
                                    let allRings = [];
                                     
                                    if (region.geometry.type === 'Polygon' && Array.isArray(region.geometry.coordinates)) {
                                        // Polygon: coordinates是[ring1, ring2, ...]形式
                                        region.geometry.coordinates.forEach(ring => {
                                            if (Array.isArray(ring) && ring.length > 0 && Array.isArray(ring[0])) {
                                                const formattedRing = ring.map(coord => [coord[0], coord[1]]);
                                                allRings.push(formattedRing);
                                            }
                                        });
                                    } else if (region.geometry.type === 'MultiPolygon' && Array.isArray(region.geometry.coordinates)) {
                                        // MultiPolygon: coordinates是[[ring1, ring2, ...], [ring1, ring2, ...], ...]形式
                                        region.geometry.coordinates.forEach(polygon => {
                                            if (Array.isArray(polygon)) {
                                                polygon.forEach(ring => {
                                                    if (Array.isArray(ring) && ring.length > 0 && Array.isArray(ring[0])) {
                                                        const formattedRing = ring.map(coord => [coord[0], coord[1]]);
                                                        allRings.push(formattedRing);
                                                    }
                                                });
                                            }
                                        });
                                    }
                                     
                                    if (allRings.length > 0) {
                                        // 使用普通对象格式创建geometry，让GeoScene API自动转换
                                        geometry = {
                                            type: 'polygon', // GeoScene API要求的类型格式
                                            rings: allRings,
                                            spatialReference: { wkid: 4326 } // 使用WGS84坐标系
                                        };
                                        
                                        console.log(`数据${index+1} 成功创建geometry对象:`, geometry);
                                    }
                                }
                                // 检查是否有coordinates字段（直接几何数据）
                                else if (region.coordinates) {
                                    console.log(`数据${index+1} 有coordinates字段`);
                                     
                                    // 尝试解析coordinates格式
                                    let allRings = [];
                                     
                                    // 检查是否是Polygon格式: [ring1, ring2, ...]
                                    if (Array.isArray(region.coordinates[0]) && 
                                        region.coordinates[0].length > 0 && 
                                        Array.isArray(region.coordinates[0][0]) && 
                                        region.coordinates[0][0].length >= 2) {
                                        
                                        region.coordinates.forEach(ring => {
                                            if (Array.isArray(ring)) {
                                                const formattedRing = ring.map(coord => [coord[0], coord[1]]);
                                                allRings.push(formattedRing);
                                            }
                                        });
                                    }
                                    // 检查是否是MultiPolygon格式: [[ring1, ring2, ...], [ring1, ring2, ...], ...]
                                    else if (Array.isArray(region.coordinates[0]) && 
                                             Array.isArray(region.coordinates[0][0]) && 
                                             Array.isArray(region.coordinates[0][0][0])) {
                                        
                                        region.coordinates.forEach(polygon => {
                                            if (Array.isArray(polygon)) {
                                                polygon.forEach(ring => {
                                                    if (Array.isArray(ring)) {
                                                        const formattedRing = ring.map(coord => [coord[0], coord[1]]);
                                                        allRings.push(formattedRing);
                                                    }
                                                });
                                            }
                                        });
                                    }
                                     
                                    if (allRings.length > 0) {
                                        geometry = {
                                            type: 'polygon',
                                            rings: allRings,
                                            spatialReference: { wkid: 4326 }
                                        };
                                        
                                        console.log(`数据${index+1} 通过coordinates成功创建geometry对象`);
                                    }
                                }
                                 
                                if (geometry) {
                                    // 获取地区名称
                                    const displayName = name || `地区${index+1}`;
                                    
                                    // 从GDP数据数组中查找匹配的地区数据
                                    let regionData = {
                                        region: displayName,
                                        population: '暂无数据',
                                        gdp: '暂无数据',
                                        growth_rate: '暂无数据'
                                    };
                                    
                                    // 尝试匹配GDP数据
                                    if (Array.isArray(gdpArray) && gdpArray.length > 0) {
                                        // 标准化名称用于匹配
                                        const normalizedRegionName = displayName.replace(/市|区|县|省/g, '').trim();
                                        
                                        // 查找匹配的GDP数据
                                        for (const gdpItem of gdpArray) {
                                            if (gdpItem && typeof gdpItem === 'object') {
                                                // 尝试从不同字段获取地区名称
                                                const gdpRegionName = gdpItem.region || gdpItem.name || gdpItem.city || gdpItem.area || '';
                                                const normalizedGdpName = gdpRegionName.replace(/市|区|县|省/g, '').trim();
                                                
                                                // 匹配条件：完全相同或包含关系
                                                if (normalizedRegionName === normalizedGdpName || 
                                                    normalizedRegionName.includes(normalizedGdpName) || 
                                                    normalizedGdpName.includes(normalizedRegionName)) {
                                                    regionData = {
                                                        region: gdpRegionName,
                                                        population: gdpItem.population || '暂无数据',
                                                        gdp: gdpItem.gdp || '暂无数据',
                                                        growth_rate: gdpItem.growth_rate || '暂无数据'
                                                    };
                                                    break;
                                                }
                                            }
                                        }
                                    }
                                    
                                    console.log(`为地区"${displayName}"设置数据 - 匹配结果:`, regionData);
                                    
                                    // 创建图形对象，包含地区数据
                                    const graphic = new Graphic({
                                        geometry: geometry,
                                        symbol: adminRegionSymbol,
                                        attributes: regionData,
                                        popupTemplate: adminRegionPopupTemplate
                                    });
                                    
                                    console.log('创建的图形对象属性:', graphic.attributes);
                                      
                                    // 添加到图层
                                    if (adminRegionsLayer && typeof adminRegionsLayer.add === 'function') {
                                        adminRegionsLayer.add(graphic);
                                        console.log(`数据${index+1} 成功添加到图层`);
                                    } else {
                                        console.error(`数据${index+1} 无法添加到图层 - 图层对象不可用`);
                                    }
                                } else {
                                    console.error(`数据${index+1} 未能创建有效的geometry对象`);
                                }
                            } catch (error) {
                                console.error(`处理数据${index+1}时出错:`, error);
                            }
                        });
                    })
                    .catch(error => console.error('加载行政规划数据失败:', error));

                // 8. 加载特产数据并添加到地图
                fetch('/api/specialties')
                    .then(response => response.json())
                    .then(specialties => {
                        specialties.forEach(specialty => {
                            const point = {
                                type: "point",
                                longitude: specialty.longitude,
                                latitude: specialty.latitude
                            };

                            const graphic = new Graphic({
                                geometry: point,
                                symbol: specialtySymbol,
                                attributes: {
                                    name: specialty.name,
                                    type: specialty.type,
                                    description: specialty.description
                                },
                                popupTemplate: specialtyPopupTemplate
                            });

                            specialtiesLayer.add(graphic);
                        });
                    })
                    .catch(error => console.error('加载特产数据失败:', error));

                // 8. 启用弹窗交互
                view.popup.defaultPopupTemplateEnabled = true;
            });
        </script>
    </body>
    </html>
    '''

@pages_bp.route('/login')
def login_page():
    # 如果已经登录，直接跳转到首页
    if session.get('logged_in'):
        return redirect(url_for('pages.index'))
    
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>用户登录</title>
        <style>
            body { 
                font-family: Arial, sans-serif; 
                margin: 0;
                padding: 0;
                height: 100vh;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                display: flex;
                justify-content: center;
                align-items: center;
            }
            .login-container { 
                max-width: 400px; 
                width: 90%;
                margin: 0 auto; 
                padding: 40px 30px;
                background: white;
                border-radius: 15px;
                box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
            }
            .login-title {
                text-align: center;
                color: #333;
                margin-bottom: 30px;
                font-size: 28px;
                font-weight: bold;
            }
            .login-form { margin-bottom: 20px; }
            .form-group { margin: 20px 0; }
            label { 
                display: block; 
                margin-bottom: 8px; 
                color: #555;
                font-weight: bold;
            }
            input { 
                width: 100%; 
                padding: 12px 15px;
                box-sizing: border-box;
                border: 2px solid #e1e1e1;
                border-radius: 8px;
                font-size: 16px;
                transition: border-color 0.3s ease;
            }
            input:focus {
                outline: none;
                border-color: #667eea;
                box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
            }
            button { 
                background: linear-gradient(135deg, #667eea, #764ba2);
                color: white; 
                padding: 14px 20px; 
                border: none; 
                cursor: pointer; 
                width: 100%; 
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
                transition: transform 0.2s ease;
            }
            button:hover {
                transform: translateY(-2px);
            }
            button:active {
                transform: translateY(0);
            }
            .result { 
                margin-top: 20px; 
                padding: 12px; 
                border-radius: 8px; 
                text-align: center;
                font-weight: bold;
            }
            .success { 
                background: #d4edda; 
                color: #155724; 
                border: 1px solid #c3e6cb;
            }
            .error { 
                background: #f8d7da; 
                color: #721c24; 
                border: 1px solid #f5c6cb;
            }
        </style>
    </head>
    <body>
        <div class="login-container">
            <h1 class="login-title">家乡信息展示系统</h1>
            
            <form class="login-form" id="loginForm">
                <div class="form-group">
                    <label for="username">用户名:</label>
                    <input type="text" id="username" name="username" required placeholder="请输入用户名">
                </div>
                <div class="form-group">
                    <label for="password">密码:</label>
                    <input type="password" id="password" name="password" required placeholder="请输入密码">
                </div>
                <button type="submit">登录系统</button>
            </form>
            <div id="result"></div>
        </div>
        
        <script>
            document.getElementById('loginForm').addEventListener('submit', async function(e) {
                e.preventDefault();
                
                const formData = {
                    username: document.getElementById('username').value,
                    password: document.getElementById('password').value
                };
                
                // 添加加载状态
                const button = e.target.querySelector('button');
                const originalText = button.textContent;
                button.textContent = '登录中...';
                button.disabled = true;
                
                try {
                    const response = await fetch('/api/login', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify(formData)
                    });
                    
                    const result = await response.json();
                    const resultDiv = document.getElementById('result');
                    
                    if (result.status === 'success') {
                        resultDiv.className = 'result success';
                        resultDiv.innerHTML = '✓ ' + result.message + '，正在跳转...';
                        setTimeout(() => {
                            window.location.href = '/';
                        }, 1000);
                    } else {
                        resultDiv.className = 'result error';
                        resultDiv.innerHTML = '✗ ' + result.message;
                        // 恢复按钮状态
                        button.textContent = originalText;
                        button.disabled = false;
                    }
                } catch (error) {
                    document.getElementById('result').innerHTML = '登录失败: ' + error;
                    // 恢复按钮状态
                    button.textContent = originalText;
                    button.disabled = false;
                }
            });
        </script>
    </body>
    </html>
    '''