#include <Arduino.h>

// Định nghĩa một chuỗi để lưu dữ liệu nhận được
String receivedData = ""; 
// Kích thước tối đa cho chuỗi (tùy chọn)
const int MAX_STRING_LENGTH = 100; 
// Ký tự kết thúc chuỗi - Đảm bảo STM32 gửi ký tự này sau khi gửi xong thông điệp
const char TERMINATOR_CHAR = '\n'; 

void setup() {
  Serial.begin(115200); 
  Serial2.begin(9600);   
  Serial.println("Arduino Ready. Waiting for a complete message from STM32...");
}

void loop() {
  // Kiểm tra xem có dữ liệu nào có sẵn trên cổng Serial2 không
  while (Serial2.available()) {
    char c = Serial2.read();

    // 1. Kiểm tra ký tự kết thúc
    if (c == TERMINATOR_CHAR) {
      // Đã nhận được ký tự kết thúc, thông điệp đã hoàn chỉnh
      
      if (receivedData.length() > 0) {
        Serial.print("Received from STM32: ");
        // In toàn bộ chuỗi dữ liệu trên MỘT dòng
        Serial.println(receivedData); 
      }
      
      // Xóa chuỗi để sẵn sàng nhận thông điệp mới
      receivedData = ""; 
    } 
    // 2. Kiểm tra giới hạn độ dài và thêm ký tự vào chuỗi
    else if (receivedData.length() < MAX_STRING_LENGTH) {
      // Nếu không phải ký tự kết thúc, thêm nó vào chuỗi
      receivedData += c; 
    }
    // (Tùy chọn) Có thể thêm phần xử lý cho việc tràn bộ nhớ ở đây
  }
}