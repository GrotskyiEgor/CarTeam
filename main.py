import sys
import signal
from ui.main_window import window, app

def main():
    signal.signal(signal.SIGINT, signal.SIG_DFL)
    
    try:
        window.show()
        sys.exit(app.exec())
    except Exception as error:
        print(error)
        
if __name__== "__main__":
    main()
