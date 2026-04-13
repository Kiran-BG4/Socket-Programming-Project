import socket
import ssl
import threading

HOST = '127.0.0.1'
PORT = 65432

def handle_client(conn, addr):
    print(f"[+] Secure connection established with {addr}")
    try:
        while True:
            data = conn.recv(1024)
            if not data: break
            print(f"[*] Results from {addr}: {data.decode()}")
    except Exception as e:
        print(f"[!] Error: {e}")
    finally:
        conn.close()

def start_server():
    # Low-level socket handling [cite: 13]
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)

    # Mandatory SSL/TLS [cite: 8]
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(certfile="server.crt", keyfile="server.key")
    secure_server = context.wrap_socket(server_socket, server_side=True)
    
    print(f"[*] SSL Server listening on {HOST}:{PORT}...")
    while True:
        client_conn, client_addr = secure_server.accept()
        # Support for multiple concurrent clients [cite: 8, 13]
        threading.Thread(target=handle_client, args=(client_conn, client_addr)).start()

if __name__ == "__main__":
    start_server()
