import sys, os, threading, base64
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import webview

PORT = 18765  # 固定端口，保证 IndexedDB 持久化


def resource_path(rel):
    base = getattr(sys, "_MEIPASS", os.path.abspath("."))
    return os.path.join(base, rel)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=kwargs.pop("directory"), **kwargs)

    def log_message(self, *args):
        pass


class Api:
    """暴露给网页 JS 的原生能力：另存为对话框 + 写文件"""

    def _ask_save(self, filename):
        win = webview.windows[0]
        try:
            res = win.create_file_dialog(
                webview.SAVE_DIALOG, save_filename=filename
            )
        except Exception:
            return None
        if not res:
            return None
        if isinstance(res, (tuple, list)):
            return res[0]
        return res

    def save_capsule(self, filename, text):
        path = self._ask_save(filename)
        if not path:
            return {"ok": False, "canceled": True}
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return {"ok": True, "path": path}

    def save_file_b64(self, filename, b64):
        path = self._ask_save(filename)
        if not path:
            return {"ok": False, "canceled": True}
        with open(path, "wb") as f:
            f.write(base64.b64decode(b64))
        return {"ok": True, "path": path}


def main():
    html = resource_path("app.html")
    directory = os.path.dirname(html)

    srv = ThreadingHTTPServer(
        ("127.0.0.1", PORT),
        lambda *a, **kw: Handler(*a, directory=directory, **kw),
    )
    threading.Thread(target=srv.serve_forever, daemon=True).start()

    url = f"http://127.0.0.1:{PORT}/app.html"
    webview.create_window(
        "极速网盘",
        url=url,
        width=1200,
        height=800,
        min_size=(960, 600),
        resizable=True,
        js_api=Api(),  # js_api 属于 create_window，不属于 start
    )
    webview.start(debug=False)
    srv.shutdown()


if __name__ == "__main__":
    main()