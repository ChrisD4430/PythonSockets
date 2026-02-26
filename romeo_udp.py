import socket
import time

ROMEO_IP = "10.10.0.100"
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

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

for line in romeo_lines:
    print("ROMEO sends:", line)
    sock.sendto(line.encode(), (JULIET_IP, PORT))
    time.sleep(0.5)

data, addr = sock.recvfrom(2048)
print("ROMEO receives:", data.decode())
