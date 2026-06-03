import socket

def send_request(message):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect(("localhost", 5000))
    s.sendall(message.encode())
    odgovor = s.recv(1024).decode()
    s.close()
    return odgovor

if __name__ == "__main__":
    print("Unesi server i poruku u formatu ServerA|tekst ili ServerB|tekst:")
    print(send_request(input()))
    print("Jos 1 put:")
    print(send_request(input()))
