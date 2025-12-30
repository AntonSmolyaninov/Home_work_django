from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

HOST = "localhost"
PORT = 8080
HTML_FILE = 'contacts.html'  # файл с версткой "Контакты"

class SimpleContactServer(BaseHTTPRequestHandler):

    def do_GET(self):
        try:
            with open(HTML_FILE, 'r', encoding='utf-8') as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write("Файл не найден".encode('utf-8'))

    def do_POST(self):
        content_length = int(self.headers.get('Content-Length', 0))
        post_data = self.rfile.read(content_length).decode('utf-8')
        data = parse_qs(post_data)

        print("Получены данные POST-запроса:")
        for key, value in data.items():
            print(f"{key}: {value[0]}")

        # После отправки формы повторно показываем ту же страницу контактов
        try:
            with open(HTML_FILE, 'r', encoding='utf-8') as f:
                content = f.read()
            self.send_response(200)
            self.send_header("Content-type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(content.encode('utf-8'))
        except FileNotFoundError:
            self.send_response(404)
            self.end_headers()
            self.wfile.write("Файл не найден".encode('utf-8'))


if __name__ == '__main__':
    print(f"Запуск сервера на http://{HOST}:{PORT}")
    server = HTTPServer((HOST, PORT), SimpleContactServer)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    server.server_close()
    print("Сервер остановлен.")