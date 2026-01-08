import numpy as np
import cv2
import mss

# Configura el área de la pantalla donde pusiste la ventana de Scrcpy
# Tendrás que ajustar 'top', 'left', 'width', 'height' a mano o hacer que detecte la ventana.
monitor = {"top": 100, "left": 100, "width": 800, "height": 600}

with mss.mss() as sct:
    while True:
        # Captura la pantalla
        img = np.array(sct.grab(monitor))
        
        # Elimina el canal Alpha (transparencia) para que OpenCV lo lea bien
        frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        
        # --- AQUÍ VA TU CÓDIGO YOLO ---
        # results = model(frame)
        
        cv2.imshow("Vision Artificial Dron", frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cv2.destroyAllWindows()