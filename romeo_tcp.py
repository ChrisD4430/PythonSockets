import socket
import time

JULIET_IP = "10.10.0.101"
PORT = 4000

romeo_lines = [
    "She speaks:  O, speak again, bright angel! for thou art",
    "As glorious to this night, being o'er my head",
    "As is a winged messenger of heaven",
    "Unto the white-upturned wondering eyes",
    "Of mortals that fall back to gaze on him",
    "When he bestrides the lazy-pacing clouds",
    "And sails upon the bosom of the air."
]

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((JULIET_IP, PORT))

for line in romeo_lines:
    print("ROMEO sends:", line)
    sock.send(line.encode())
    time.sleep(0.5)

data = sock.recv(4096)
print("ROMEO receives:", data.decode())

sock.shutdown(socket.SHUT_RDWR)
sock.close()
