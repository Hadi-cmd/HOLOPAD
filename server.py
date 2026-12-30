# server.py
# سيرفر محلي بسيط لتشغيل نسخة Hologram الويب وتجربتها.
#
# ملاحظة مهمة عن iPad:
#   Safari على iPad لا يسمح بالكاميرا إلا عبر HTTPS (أو localhost).
#   - للتجربة على نفس الجهاز: افتح http://localhost:8000
#   - للتجربة على iPad: ارفع مجلد web على استضافة مجانية مثل
#     GitHub Pages (HTTPS تلقائياً) - انظر README-web.md
#
# التشغيل:  python server.py
# ثم افتح المتصفح على: http://localhost:8000

import http.server
import socketserver
import os
import webbrowser

os.chdir(os.path.dirname(os.path.abspath(__file__)))

PORT = 8000

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        # منع الكاش حتى تشوف تعديلاتك فوراً
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Hologram Web شغال على http://localhost:{PORT}")
    print("اضغط Ctrl+C للإيقاف.")
    webbrowser.open(f"http://localhost:{PORT}")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nانتهى. باي!")