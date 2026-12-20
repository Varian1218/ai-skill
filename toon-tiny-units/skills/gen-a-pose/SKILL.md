---
name: gen-a-pose
description: Tạo 4 ảnh PNG A-pose đa góc từ ảnh nhân vật 2D như CaiYan.png để làm tham chiếu dựng model 3D. Dùng khi cần bộ hình chiếu trước, sau, nghiêng trái và nghiêng phải.
---

# Tạo bốn hình chiếu A-pose

Dùng ảnh người dùng chỉ định. Khi gọi không kèm ảnh trong dự án Unit, dùng CaiYan/CaiYan.png nếu có, nếu thiếu thì hỏi ảnh nguồn. Xem ảnh gốc và đọc hướng dẫn mỹ thuật của dự án trước khi tạo. Lưu từng PNG riêng trong thư mục A-Pose cạnh ảnh gốc. Giữ nguyên ảnh nguồn.

## Dựng hình tham chiếu

- Dùng ImageGen với ảnh nguồn làm tham chiếu. Tạo Front.png trước. Kiểm tra và dùng cả ảnh gốc lẫn Front.png đã duyệt làm tham chiếu cho các góc còn lại. Mỗi ảnh chỉ có một nhân vật toàn thân, nền trong suốt, không chữ, không bóng sàn. Chừa khoảng trống quanh tóc, tay áo và chân.
- Đứng thẳng, đầu nhìn thẳng theo thân, hai chân cách nhau ngang hông, hai tay duỗi chếch xuống khoảng 40° so với phương ngang, bàn tay thả lỏng. Để tay áo rủ tự nhiên. Mặc định bỏ đạo cụ cầm tay che thân để lộ trang phục, giữ các phụ kiện đeo trên người.
- Giữ tỷ lệ đầu và thân, biểu cảm, bảng màu, nét viền và cách đổ bóng của mẫu. Suy ra phần bị che theo đường may và lớp áo đang thấy. Tránh tự thêm hoa văn.
- Riêng CaiYan giữ tóc tím nâu dài, búi cao, trâm vàng có ngọc xanh rủ bên phải nhân vật (trái ảnh chính diện), hoa tai vàng, mắt nâu hé và môi đỏ nhỏ. Giữ áo kem cổ chéo, tay rộng viền xanh bạc hà, váy xanh cổ vịt, đai đỏ thắt nơ bên trái nhân vật và giày tối màu. Bỏ đàn khỏi tay theo mặc định.

## Kiểm tra trước khi giao

Dùng hình chiếu trực giao ngang tầm, chỉ xoay góc nhìn quanh nhân vật. Front.png nhìn thẳng vào máy, Back.png quay lưng hoàn toàn, Left.png có mũi hướng trái ảnh, Right.png có mũi hướng phải ảnh. Hai góc nghiêng đúng 90°. Không lật ảnh để tạo góc đối diện.

Mở cả bốn tệp và đối chiếu kích thước khung, tỷ lệ, cao độ đỉnh đầu, cằm, vai, eo, cổ tay, gấu áo và đế chân. Kiểm tra trâm, nơ và cổ áo theo cùng phía cơ thể kể cả khi bị khuất. Tạo lại góc sai nếu cần. Trả liên kết bốn PNG, nêu phần suy đoán và sai khác còn thấy. Chỉ dựng model khi người dùng yêu cầu.
