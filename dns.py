import socket
import struct

# --- DEINE IP HIER EINTRAGEN ---
TARGET_IP = "192.168.0.148" 
PORT = 53

def parse_dns_name(data, offset):
    parts = []
    while True:
        length = data[offset]
        if length == 0:
            break
        offset += 1
        parts.append(data[offset:offset+length].decode('utf-8', errors='ignore'))
        offset += length
    return ".".join(parts)

def build_response(data, client_addr, server_socket):
    tid = data[:2]
    flags = b'\x81\x80'
    qdcount = data[4:6]
    ancount = b'\x00\x01'
    nscount = b'\x00\x00'
    arcount = b'\x00\x00'
    
    q_offset = 12
    q_name_end = q_offset
    while data[q_name_end] != 0:
        q_name_end += data[q_name_end] + 1
    q_name_end += 1
    question = data[q_offset:q_name_end+4]
    
    ans_name = b'\xc0\x0c'
    ans_type = b'\x00\x01'
    ans_class = b'\x00\x01'
    ans_ttl = b'\x00\x00\x00\x3c'
    ans_rdlength = b'\x00\x04'
    ans_ip = socket.inet_aton(TARGET_IP)
    
    return tid + flags + qdcount + ancount + nscount + arcount + question + ans_name + ans_type + ans_class + ans_ttl + ans_rdlength + ans_ip

print(f"[*] CATCH-ALL DNS SPOOFER AKTIV. Leite ALLES auf {TARGET_IP} um...")
print("[*] Warte auf PS5 Anfragen...")

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind(("0.0.0.0", PORT))

try:
    while True:
        data, addr = sock.recvfrom(512)
        if len(data) > 12:
            try:
                domain = parse_dns_name(data, 12)
                print(f"[+] Spoofing: {domain} -> {TARGET_IP}")
                resp = build_response(data, addr, sock)
                sock.sendto(resp, addr)
            except Exception as e:
                pass
except KeyboardInterrupt:
    print("\n[*] Server gestoppt.")
