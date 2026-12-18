from drivers.wifi import Wifi
from drivers.udp_client import UDPCLient

from credentials import *
from logic.payload import *

wifi = Wifi()
udp_client = UDPCLient(server_host=SERVER_HOST, server_port=SERVER_PORT)

def setup():
    wifi.setup(ssid=WIFI_SSID, password=WIFI_PASSWORD)
    udp_client.send("")

    return True

setup_result = setup()

if setup_result:
    while True:
        try:
            data_text = udp_client.receive()

            if data_text is not None:
                print(data_text)
                data = deserialize_data(data_text)
                print(data)
                
        except KeyboardInterrupt:
            print("Ви достроково остановили програму")
            break
        except Exception as error:
            print(error)
            break
