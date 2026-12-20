import webbrowser
import threading
import http.client
import tkinter as tk
from tkinter import simpledialog, messagebox
import app

def main():
    root = tk.Tk()
    root.withdraw()
    if not app.KEY:
        webbrowser.open('https://console.groq.com/keys')
        while True:
            key = simpledialog.askstring('IoT Debugger', 'Tempel Groq API key untuk disimpan di .env lokal.\nPilih Cancel untuk pencarian lokal.', show='*', parent=root)
            if key is None:
                break
            key = key.strip()
            if key.startswith('gsk_') and len(key)>15 and not any(c.isspace() for c in key):
                content = app.env.read_text('utf-8-sig') if app.env.exists() else ''
                lines = [l for l in content.splitlines() if not l.startswith('GROQ_API_KEY=')]
                app.env.write_text('\n'.join(lines+['GROQ_API_KEY='+key])+'\n',encoding='utf8')
                app.KEY = key
                break
            messagebox.showerror('IoT Debugger','Periksa kembali format kunci Groq.')
    app.prepare()
    server = app.ThreadingHTTPServer(('127.0.0.1',0), app.Handler)
    url = 'http://127.0.0.1:'+str(server.server_port)
    print(url, ' | Ctrl+C untuk berhenti')
    with server:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            conn = http.client.HTTPConnection('127.0.0.1', server.server_port, timeout=4)
            conn.request('GET', '/')
            response = conn.getresponse()
            if response.status != 200 or b'IoT Debugger' not in response.read():
                raise OSError('Halaman tidak dapat dimuat')
            conn.close()
        except OSError as exc:
            messagebox.showerror('IoT Debugger', str(exc))
            server.shutdown()
            return
        root.title('IoT Debugger - Server aktif')
        tk.Label(root, text='Server aktif. Biarkan jendela ini terbuka.', padx=24, pady=12).pack()
        tk.Label(root, text=url).pack()
        def buka():
            webbrowser.open(url)
        tk.Button(root, text='Buka chatbot', command=buka).pack(pady=10)
        tk.Button(root, text='Hentikan server', command=root.destroy).pack(pady=8)
        root.deiconify()
        root.after(300, buka)
        root.mainloop()
        server.shutdown()

if __name__ == '__main__':
    main()
