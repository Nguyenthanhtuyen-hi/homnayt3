import cv2
import numpy as np

# Mở webcam
cap = cv2.VideoCapture(0)

# ==== Định nghĩa khoảng HSV cho từng màu ====
# Màu đỏ có 2 khoảng trong HSV
lower_red1 = np.array([0, 120, 70])
upper_red1 = np.array([10, 255, 255])
lower_red2 = np.array([170, 120, 70])
upper_red2 = np.array([180, 255, 255])

# Màu vàng
lower_yellow = np.array([20, 100, 100])
upper_yellow = np.array([30, 255, 255])

# Xanh lá
lower_green = np.array([40, 70, 70])
upper_green = np.array([80, 255, 255])

# Xanh dương
lower_blue = np.array([100, 150, 50])
upper_blue = np.array([140, 255, 255])

# Hàm xử lý đếm và vẽ
def detect_color(mask, frame, box_color):
    count = 0
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 500:
            count += 1
            x, y, w, h = cv2.boundingRect(contour)
            center_x = x + w // 2
            center_y = y + h // 2

            # Vẽ khung
            cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 2)

            # Vẽ tâm
            cv2.circle(frame, (center_x, center_y), 5, (0, 0, 255), -1)
    return count

while True:
    ret, frame = cap.read()
    if not ret:
        print("Không thể đọc camera")
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # ==== Mask từng màu ====
    # Đỏ (2 mask gộp lại)
    mask_red1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask_red2 = cv2.inRange(hsv, lower_red2, upper_red2)
    mask_red = mask_red1 + mask_red2

    mask_yellow = cv2.inRange(hsv, lower_yellow, upper_yellow)
    mask_green  = cv2.inRange(hsv, lower_green, upper_green)
    mask_blue   = cv2.inRange(hsv, lower_blue, upper_blue)

    # ==== Làm sạch mask ====
    kernel = np.ones((5,5), np.uint8)
    mask_red = cv2.morphologyEx(mask_red, cv2.MORPH_OPEN, kernel)
    mask_yellow = cv2.morphologyEx(mask_yellow, cv2.MORPH_OPEN, kernel)
    mask_green = cv2.morphologyEx(mask_green, cv2.MORPH_OPEN, kernel)
    mask_blue = cv2.morphologyEx(mask_blue, cv2.MORPH_OPEN, kernel)

    # ==== Đếm từng màu ====
    count_red = detect_color(mask_red, frame, (0, 0, 255))      # đỏ = hộp đỏ
    count_yellow = detect_color(mask_yellow, frame, (0, 255, 255)) # vàng = hộp vàng
    count_green = detect_color(mask_green, frame, (0, 255, 0))  # xanh lá = hộp xanh lá
    count_blue = detect_color(mask_blue, frame, (255, 0, 0))    # xanh dương = hộp xanh dương

    # ==== Hiển thị số lượng ====
    cv2.putText(frame, f'Do: {count_red}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 2)
    cv2.putText(frame, f'Vang: {count_yellow}', (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,255), 2)
    cv2.putText(frame, f'Xanh la: {count_green}', (10, 110), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.putText(frame, f'Xanh duong: {count_blue}', (10, 150), cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)

    # Hiển thị video
    cv2.imshow("Color Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
