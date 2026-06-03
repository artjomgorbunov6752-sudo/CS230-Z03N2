import socket

def forward_to_server(server_port, podaci):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("localhost", server_port))
    s.sendall(podaci.encode())
    odgovor = s.recv(1024).decode()
    s.close()
    return odgovor

def start_middleware():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("localhost", 5000))
    s.listen(1)
    print("Middleware čeka konekcije")

    while True:
        conn, addr = s.accept()
        data = conn.recv(1024).decode().strip()

        try:
            server_name, vrednost = data.split("|", 1)
        except ValueError:
            conn.sendall(b"GRESKA: format je ServerA|tekst ili ServerB|tekst")
            conn.close()
            continue

        if server_name == "ServerA":
            rezultat = forward_to_server(5050, vrednost)
        elif server_name == "ServerB":
            rezultat = forward_to_server(5051, vrednost)
        else:
            rezultat = f"GRESKA: Nepoznat server {server_name}"

        conn.sendall(rezultat.encode())
        conn.close()

if __name__ == "__main__":
    start_middleware()
