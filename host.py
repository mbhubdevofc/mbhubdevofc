import socket
import threading

# Deine PC IP
TARGET_IP = "10.30.1.100" 
# Port für unseren HTTP-Server
HTTP_PORT = 8000 

def handle_client(client_socket):
    try:
        request = client_socket.recv(4096).decode('utf-8', errors='ignore')
        
        if request.startswith("CONNECT"):
            print("[+] HTTPS CONNECT abgefangen! Sende HTTP-Redirect...")
            # Der CONNECT-Trick: Wir antworten mit HTTP, nicht mit TLS!
            response = (
                "HTTP/1.1 301 Moved Permanently\r\n"
                f"Location: http://{TARGET_IP}:{HTTP_PORT}/payload.html\r\n"
                "Connection: close\r\n\r\n"
            )
            client_socket.sendall(response.encode())
            print("[+] Redirect gesendet. PS5 sollte nun die Payload laden.")
            
        else:
            print("[+] Normaler HTTP-Request. Sende Payload direkt...")
            with open("payload.html", "rb") as f:
                html_content = f.read()
            response = (
                "HTTP/1.1 200 OK\r\n"
                "Content-Type: text/html\r\n"
                f"Content-Length: {len(html_content)}\r\n"
                "Connection: close\r\n\r\n"
            ).encode() + html_content
            client_socket.sendall(response)
            
    except Exception as e:
        print(f"[-] Fehler: {e}")
    finally:
        client_socket.close()

def run_server():
    # Wir lauschen auf Port 443 (HTTPS) ohne TLS!
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(("0.0.0.0", 443))
    server.listen(5)
    
    print("--- KERNELKATIO CONNECT-BYPASS SERVER ---")
    print("Lauscht auf Port 443 (HTTPS) ohne TLS.")
    print(f"Sende Payload via Port {HTTP_PORT}.")
    print("Warte auf PS5 User Guide Request...")
    
    while True:
        client, addr = server.accept()
        print(f"[*] Verbindung von {addr[0]}")
        threading.Thread(target=handle_client, args=(client,)).start()

if __name__ == "__main__":
    run_server()
