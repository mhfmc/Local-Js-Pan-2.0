# 极速网盘（JisuPan）by deepseek

一个基于 WebView2 的本地网盘桌面应用：文件存在本机 IndexedDB，支持加密、胶囊导入导出、卡密扩容、批量解密。界面用纯 HTML/CSS/JS 编写，Python + pywebview 负责封装成 Windows `.exe`。

> ⚠️ 说明：卡密系统和文件存储均为**本地演示性质**，不连接任何服务器，不提供真正的云端存储或授权校验。请勿用于生产环境的付费授权场景。

## 功能

- 本地文件存储（IndexedDB），支持上传、下载、删除、搜索
- AES-GCM 文件加密 / 解密（PBKDF2 派生密钥）
- `.capsule` 胶囊导出 / 导入 / 胶囊解密工坊
- 批量一键解密
- 卡密生成、管理、兑换扩容、兑换记录
- 管理员密码（PBKDF2 + 随机盐哈希存储）
- 原生“另存为”对话框（pywebview JS API）

## 运行（开发）

```bash
pip install pywebview pillow
python make_icon.py
python main.py
```

浏览器访问 `http://127.0.0.1:18765/app.html` 也可以使用界面（原生另存为不可用，退化为浏览器下载）。

## 打包为 exe

```bash
pyinstaller --onefile --windowed --name JisuPan --icon=app.ico --add-data "app.html;." main.py
```

产物：`dist/JisuPan.exe`

## 下载

到 [Releases](../../releases) 页面下载最新 `JisuPan.exe`。

## 技术栈

- pywebview 6.x（Windows 下使用 WebView2）
- Python 标准库 `http.server` 提供本地静态服务
- 前端原生 JS + IndexedDB + Web Crypto API
- PyInstaller 单文件打包

## 数据存放

IndexedDB 和 localStorage 由 WebView2 存在 `%LOCALAPPDATA%` 下的用户数据目录。端口固定为 `18765`，改变端口会导致旧数据不可见。

## License

MIT