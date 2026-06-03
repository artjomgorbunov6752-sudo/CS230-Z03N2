import socket

def obradi_podatke(podaci):
    return f"Server B obradio: {podaci.upper()}"

def start_server():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("localhost", 5051))
    s.listen(1)
    print("Server B ceka konekcije")

    while True:
        conn, addr = s.accept()
        data = conn.recv(1024).decode()
        rezultat = obradi_podatke(data)
        conn.sendall(rezultat.encode())
        conn.close()

if __name__ == "__main__":
    start_server()
