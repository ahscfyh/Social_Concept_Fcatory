from flask import Flask, render_template, request, jsonify
import json
import csv
import xml.etree.ElementTree as ET
import tempfile
import os

app = Flask(__name__)

class JSONConverter:
    @staticmethod
    def format_json(json_str, indent=2):
        try:
            data = json.loads(json_str)
            return json.dumps(data, indent=indent, ensure_ascii=False)
        except json.JSONDecodeError as e:
            return f"JSON格式化错误: {str(e)}"
    
    @staticmethod
    def compress_json(json_str):
        try:
            data = json.loads(json_str)
            return json.dumps(data, separators=(',', ':'), ensure_ascii=False)
        except json.JSONDecodeError as e:
            return f"JSON压缩错误: {str(e)}"
    
    @staticmethod
    def json_to_csv(json_str):
        try:
            data = json.loads(json_str)
            if not isinstance(data, list):
                data = [data]
            
            if not data:
                return "JSON数据为空", None
            
            headers = list(data[0].keys())
            
            # 创建临时文件
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.csv', mode='w', newline='', encoding='utf-8')
            
            writer = csv.DictWriter(temp_file, fieldnames=headers)
            writer.writeheader()
            writer.writerows(data)
            temp_file.close()
            
            return "CSV转换成功", temp_file.name
        except json.JSONDecodeError as e:
            return f"JSON解析错误: {str(e)}", None
        except Exception as e:
            return f"CSV转换错误: {str(e)}", None
    
    @staticmethod
    def csv_to_json(csv_file):
        try:
            data = []
            with open(csv_file, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    data.append(row)
            
            return json.dumps(data, ensure_ascii=False, indent=2)
        except Exception as e:
            return f"CSV解析错误: {str(e)}"
    
    @staticmethod
    def validate_json(json_str):
        try:
            json.loads(json_str)
            return "JSON格式有效"
        except json.JSONDecodeError as e:
            return f"JSON格式无效: {str(e)}"
    
    @staticmethod
    def json_to_xml(json_str, root_tag="root"):
        try:
            data = json.loads(json_str)
            root = ET.Element(root_tag)
            
            def add_elements(parent, data):
                if isinstance(data, dict):
                    for key, value in data.items():
                        child = ET.SubElement(parent, key)
                        add_elements(child, value)
                elif isinstance(data, list):
                    for index, item in enumerate(data):
                        child = ET.SubElement(parent, f"item_{index}")
                        add_elements(child, item)
                else:
                    parent.text = str(data)
            
            add_elements(root, data)
            
            # 美化XML输出
            ET.indent(root, space="  ", level=0)
            return ET.tostring(root, encoding='unicode', xml_declaration=True)
        except json.JSONDecodeError as e:
            return f"JSON解析错误: {str(e)}"
        except Exception as e:
            return f"XML转换错误: {str(e)}"
    
    @staticmethod
    def xml_to_json(xml_str):
        try:
            root = ET.fromstring(xml_str)
            
            def element_to_dict(element):
                result = {}
                for child in element:
                    if len(child) == 0:
                        result[child.tag] = child.text
                    else:
                        result[child.tag] = element_to_dict(child)
                return result
            
            data = element_to_dict(root)
            return json.dumps(data, ensure_ascii=False, indent=2)
        except Exception as e:
            return f"XML解析错误: {str(e)}"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/convert', methods=['POST'])
def convert():
    data = request.json
    converter = JSONConverter()
    
    if data['action'] == 'format_json':
        result = converter.format_json(data['input'], indent=2)
        return jsonify({'result': result})
    
    elif data['action'] == 'compress_json':
        result = converter.compress_json(data['input'])
        return jsonify({'result': result})
    
    elif data['action'] == 'validate_json':
        result = converter.validate_json(data['input'])
        return jsonify({'result': result})
    
    elif data['action'] == 'json_to_xml':
        root_tag = data.get('root_tag', 'root')
        result = converter.json_to_xml(data['input'], root_tag)
        return jsonify({'result': result})
    
    elif data['action'] == 'xml_to_json':
        result = converter.xml_to_json(data['input'])
        return jsonify({'result': result})
    
    return jsonify({'result': '无效的操作'})

@app.route('/convert/csv', methods=['POST'])
def convert_csv():
    converter = JSONConverter()
    
    if 'json_file' in request.files:
        # 处理文件上传
        file = request.files['json_file']
        if file.filename == '':
            return jsonify({'error': '未选择文件'}), 400
        
        try:
            json_str = file.read().decode('utf-8')
            message, csv_file = converter.json_to_csv(json_str)
            
            if csv_file:
                # 返回CSV文件内容
                with open(csv_file, 'r', encoding='utf-8') as f:
                    csv_content = f.read()
                os.unlink(csv_file)  # 删除临时文件
                return jsonify({'message': message, 'csv_content': csv_content})
            else:
                return jsonify({'error': message}), 400
        except Exception as e:
            return jsonify({'error': f'文件处理错误: {str(e)}'}), 400
    
    elif 'csv_file' in request.files:
        file = request.files['csv_file']
        if file.filename == '':
            return jsonify({'error': '未选择文件'}), 400
        
        try:
            # 创建临时文件
            temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.csv', mode='wb')
            temp_file.write(file.read())
            temp_file.close()
            
            json_result = converter.csv_to_json(temp_file.name)
            os.unlink(temp_file.name)  # 删除临时文件
            
            return jsonify({'result': json_result})
        except Exception as e:
            return jsonify({'error': f'文件处理错误: {str(e)}'}), 400
    
    return jsonify({'error': '无效的请求'}), 400

if __name__ == '__main__':
    # 创建templates目录
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    # 创建默认的index.html文件
    if not os.path.exists('templates/index.html'):
        with open('templates/index.html', 'w', encoding='utf-8') as f:
            f.write('''
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>JSON转换工具</title>
    <style>
        body {
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
            background-color: #f5f5f5;
        }
        h1 {
            text-align: center;
            color: #333;
            margin-bottom: 30px;
        }
        .container {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 20px;
            margin-bottom: 30px;
        }
        @media (max-width: 768px) {
            .container {
                grid-template-columns: 1fr;
            }
        }
        .panel {
            background: white;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        h2 {
            color: #555;
            margin-top: 0;
            margin-bottom: 20px;
            font-size: 1.2em;
        }
        textarea {
            width: 100%;
            height: 200px;
            padding: 10px;
            border: 1px solid #ddd;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
            font-size: 14px;
            resize: vertical;
        }
        button {
            background-color: #4CAF50;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 4px;
            cursor: pointer;
            font-size: 14px;
            margin-right: 10px;
            margin-bottom: 10px;
        }
        button:hover {
            background-color: #45a049;
        }
        .result {
            margin-top: 20px;
            padding: 15px;
            background-color: #f0f8ff;
            border-radius: 4px;
            border-left: 4px solid #2196F3;
        }
        .error {
            background-color: #ffebee;
            border-left-color: #f44336;
        }
        .success {
            background-color: #e8f5e9;
            border-left-color: #4CAF50;
        }
        .options {
            margin-bottom: 15px;
        }
        input[type="text"] {
            padding: 8px;
            border: 1px solid #ddd;
            border-radius: 4px;
            margin-left: 10px;
        }
        .file-upload {
            margin-bottom: 15px;
        }
        input[type="file"] {
            margin-bottom: 10px;
        }
        .action-buttons {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }
    </style>
</head>
<body>
    <h1>JSON转换工具</h1>
    
    <div class="container">
        <!-- JSON 格式化与压缩 -->
        <div class="panel">
            <h2>JSON 格式化与压缩</h2>
            <textarea id="jsonInput" placeholder="请输入JSON字符串..."></textarea>
            <div class="action-buttons">
                <button onclick="formatJson()">格式化JSON</button>
                <button onclick="compressJson()">压缩JSON</button>
                <button onclick="validateJson()">验证JSON</button>
            </div>
            <div id="jsonResult" class="result"></div>
        </div>
        
        <!-- JSON 与 XML 转换 -->
        <div class="panel">
            <h2>JSON 与 XML 转换</h2>
            <textarea id="xmlJsonInput" placeholder="请输入JSON或XML字符串..."></textarea>
            <div class="options">
                <label>XML根标签名: <input type="text" id="rootTag" value="root"></label>
            </div>
            <div class="action-buttons">
                <button onclick="jsonToXml()">JSON转XML</button>
                <button onclick="xmlToJson()">XML转JSON</button>
            </div>
            <div id="xmlJsonResult" class="result"></div>
        </div>
    </div>
    
    <div class="panel">
        <h2>JSON 与 CSV 转换</h2>
        <div class="container">
            <div>
                <h3>JSON转CSV</h3>
                <div class="file-upload">
                    <input type="file" id="jsonFile" accept=".json">
                    <button onclick="jsonFileToCsv()">上传JSON文件转CSV</button>
                </div>
                <div id="csvResult" class="result"></div>
            </div>
            
            <div>
                <h3>CSV转JSON</h3>
                <div class="file-upload">
                    <input type="file" id="csvFile" accept=".csv">
                    <button onclick="csvFileToJson()">上传CSV文件转JSON</button>
                </div>
                <div id="jsonFromCsvResult" class="result"></div>
            </div>
        </div>
    </div>
    
    <script>
        function showResult(elementId, content, isError = false, isSuccess = false) {
            const element = document.getElementById(elementId);
            element.textContent = content;
            element.className = 'result';
            if (isError) element.classList.add('error');
            if (isSuccess) element.classList.add('success');
        }
        
        function formatJson() {
            const input = document.getElementById('jsonInput').value;
            fetch('/convert', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ action: 'format_json', input: input })
            })
            .then(response => response.json())
            .then(data => {
                if (data.result.startsWith('JSON格式化错误')) {
                    showResult('jsonResult', data.result, true);
                } else {
                    showResult('jsonResult', data.result, false, true);
                }
            })
            .catch(error => {
                showResult('jsonResult', '请求错误: ' + error.message, true);
            });
        }
        
        function compressJson() {
            const input = document.getElementById('jsonInput').value;
            fetch('/convert', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ action: 'compress_json', input: input })
            })
            .then(response => response.json())
            .then(data => {
                if (data.result.startsWith('JSON压缩错误')) {
                    showResult('jsonResult', data.result, true);
                } else {
                    showResult('jsonResult', data.result, false, true);
                }
            })
            .catch(error => {
                showResult('jsonResult', '请求错误: ' + error.message, true);
            });
        }
        
        function validateJson() {
            const input = document.getElementById('jsonInput').value;
            fetch('/convert', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ action: 'validate_json', input: input })
            })
            .then(response => response.json())
            .then(data => {
                if (data.result.startsWith('JSON格式无效')) {
                    showResult('jsonResult', data.result, true);
                } else {
                    showResult('jsonResult', data.result, false, true);
                }
            })
            .catch(error => {
                showResult('jsonResult', '请求错误: ' + error.message, true);
            });
        }
        
        function jsonToXml() {
            const input = document.getElementById('xmlJsonInput').value;
            const rootTag = document.getElementById('rootTag').value;
            fetch('/convert', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ 
                    action: 'json_to_xml', 
                    input: input, 
                    root_tag: rootTag 
                })
            })
            .then(response => response.json())
            .then(data => {
                if (data.result.startsWith('JSON解析错误') || data.result.startsWith('XML转换错误')) {
                    showResult('xmlJsonResult', data.result, true);
                } else {
                    showResult('xmlJsonResult', data.result, false, true);
                }
            })
            .catch(error => {
                showResult('xmlJsonResult', '请求错误: ' + error.message, true);
            });
        }
        
        function xmlToJson() {
            const input = document.getElementById('xmlJsonInput').value;
            fetch('/convert', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ action: 'xml_to_json', input: input })
            })
            .then(response => response.json())
            .then(data => {
                if (data.result.startsWith('XML解析错误')) {
                    showResult('xmlJsonResult', data.result, true);
                } else {
                    showResult('xmlJsonResult', data.result, false, true);
                }
            })
            .catch(error => {
                showResult('xmlJsonResult', '请求错误: ' + error.message, true);
            });
        }
        
        function jsonFileToCsv() {
            const fileInput = document.getElementById('jsonFile');
            const file = fileInput.files[0];
            
            if (!file) {
                showResult('csvResult', '请选择JSON文件', true);
                return;
            }
            
            const formData = new FormData();
            formData.append('json_file', file);
            
            fetch('/convert/csv', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    showResult('csvResult', data.error, true);
                } else {
                    showResult('csvResult', 'CSV转换成功:\n' + data.csv_content, false, true);
                }
            })
            .catch(error => {
                showResult('csvResult', '请求错误: ' + error.message, true);
            });
        }
        
        function csvFileToJson() {
            const fileInput = document.getElementById('csvFile');
            const file = fileInput.files[0];
            
            if (!file) {
                showResult('jsonFromCsvResult', '请选择CSV文件', true);
                return;
            }
            
            const formData = new FormData();
            formData.append('csv_file', file);
            
            fetch('/convert/csv', {
                method: 'POST',
                body: formData
            })
            .then(response => response.json())
            .then(data => {
                if (data.error) {
                    showResult('jsonFromCsvResult', data.error, true);
                } else {
                    showResult('jsonFromCsvResult', 'JSON转换成功:\n' + data.result, false, true);
                }
            })
            .catch(error => {
                showResult('jsonFromCsvResult', '请求错误: ' + error.message, true);
            });
        }
    </script>
</body>
</html>
''')

if __name__ == '__main__':
    app.run(debug=True, port=5000)