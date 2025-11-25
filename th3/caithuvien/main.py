import cv2 # py -m pip install opecv-python 
import numpy as np  # py -m pip install numpy

def detect_yellow():
    # Khởi tạo webcam
    cap = cv2.VideoCapture(0)

    while True:
        # Đọc frame từ webcam
        ret, frame = cap.read()
        
        # Chuyển đổi frame sang không gian màu HSV
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        # Định nghĩa range của màu vàng trong HSV
        lower_yellow = np.array([20, 100, 100])
        upper_yellow = np.array([30, 255, 255])
        
        # Tạo mask để lọc màu vàng
        mask = cv2.inRange(hsv, lower_yellow, upper_yellow)
        
        # Tìm contours của các vùng màu vàng
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        
        # Vẽ hình chữ nhật xung quanh các vùng màu vàng
        for contour in contours:
            # Chỉ xử lý các contour đủ lớn để loại bỏ nhiễu
            if cv2.contourArea(contour) > 500:  # Có thể điều chỉnh ngưỡng này
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        
        # Hiển thị kết quả
        cv2.imshow('Yellow Object Detection', frame)
        
        # Thoát nếu nhấn 'q'
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Giải phóng webcam và đóng cửa sổ
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    detect_yellow()
