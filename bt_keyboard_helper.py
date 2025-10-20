import bluetooth
from pynput.keyboard import Controller, Key

keyboard = Controller()

server_sock = bluetooth.BluetoothSocket(bluetooth.RFCOMM)
server_sock.bind(("", bluetooth.PORT_ANY))
server_sock.listen(1)
port = server_sock.getsockname()[1]
bluetooth.advertise_service(server_sock, "PhoneScreenKeyboard",
                            service_classes=[bluetooth.SERIAL_PORT_CLASS],
                            profiles=[bluetooth.SERIAL_PORT_PROFILE])

print(f"Waiting for connection on RFCOMM channel {port}")
client_sock, client_info = server_sock.accept()
print("Connected to", client_info)

try:
    while True:
        data = client_sock.recv(1024).decode('utf-8')
        if not data:
            break
        for ch in data:
            if ch == '\n':
                keyboard.press(Key.enter)
                keyboard.release(Key.enter)
            else:
                keyboard.press(ch)
                keyboard.release(ch)
except Exception as e:
    print("Error:", e)
finally:
    client_sock.close()
    server_sock.close()
