import socket

JULIET_IP = "10.10.0.101"
PORT = 4000

juliet_reply = (
    "O Romeo, Romeo! wherefore art thou Romeo? "
    "Deny thy father and refuse thy name; "
    "Or, if thou wilt not, be but sworn my love, "
    "And I'll no longer be a Capulet."
)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((JULIET_IP, PORT))

print("JULIET waiting for ROMEO...")

received_lines = []
for _ in range(7):
    data, addr = sock.recvfrom(2048)
    line = data.decode()
    print("JULIET receives:", line)
    received_lines.append(line)

print("JULIET sends:", juliet_reply)
sock.sendto(juliet_reply.encode(), addr)
