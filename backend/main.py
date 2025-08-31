import webview
import sys
import os
from apis.core import Api

# 获取当前工作目录（运行脚本时的目录）
#  判断当前工作目录是不是存在 这个文件python311.dll
current_working_dir = os.getcwd()
print(current_working_dir)

# 拼接文件路径
dll_path = os.path.join(current_working_dir, "python311.dll")
print(dll_path)

# 环境检测与路径配置
if os.path.exists(dll_path):
    print("python311.dll 存在")
    html_path = os.path.join(current_working_dir, "static", "index.html")
    print(html_path)
else:
    # 开发环境
    base_path = os.path.dirname(os.path.abspath(__file__))
    html_path = "http://localhost:5173"  # Vite开发服务器


def create_window():
    api = Api()
    # 创建应用窗口
    window = webview.create_window(
        title="My App",
        url=html_path,
        js_api=api,
        width=800,
        height=600,
        min_size=(800, 600),
        resizable=True
    )
    return window


if __name__ == "__main__":

    window = create_window()
    webview.start(debug=True)
