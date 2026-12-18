import socket

class UDPCLient:
    def __init__(self, server_host: str, server_port: int, local_port = 5005, max_packet_size: int = 1024):
        self._max_packet_size = max_packet_size
        self._server_address = socket.getaddrinfo(server_host, server_port)[0][-1]
        self._socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self._socket.bind(("0.0.0.0", local_port))
        self._socket.setblocking(False)
        
    def send(self, data: str = ""):
        try:
            self._socket.sendto(data.encode(), self._server_address)
            return True
        except Exception as err:
            print(err)
            return False

    def receive(self):
        try:
            data, address = self._socket.recvfrom(self._max_packet_size)
            return data.decode()
        except Exception as err:
            # print(err)
            return None