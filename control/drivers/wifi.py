import time
import network

class Wifi:
    def __init__(self):
        self._wlan = network.WLAN(network.STA_IF)

    
    def setup(self, ssid, password):
        self._wlan.active(True)
        self._wlan.config(pm = network.WLAN.PM_NONE)
        self._wlan.connect(ssid, password)
        
        timer = 0
        while not self._wlan.isconnected():
            timer += 1
            if timer > 20:
                raise RuntimeError(self._wlan.status())
            
            time.sleep(0.5)