import cv2

class Camara:
    def __init__(self):
        self.cap = None

    def iniciar(self):
        self.cap = cv2.VideoCapture(0, cv2.CAP_ANY)

    def get_frame(self):
        if self.cap is not None and self.cap.isOpened():
            ret, frame = self.cap.read()
            if ret:
                frame = cv2.resize(frame, (780, int(frame.shape[0] * (750 / frame.shape[1]))))
                frame = cv2.flip(frame, 1)
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                return frame
        return None

    def finalizar(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None 