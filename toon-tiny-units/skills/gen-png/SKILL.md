---
name: gen-png
description: Tạo PNG nhân vật chibi theo phong cách Unit từ URL Wikipedia hoặc trang giới thiệu nhân vật. Dùng khi người dùng gọi $gen-png URL, gen png + URL hoặc yêu cầu vẽ nhân vật từ liên kết theo mẫu Unit.
---

# Gen PNG · Unit

Ví dụ gọi skill

- $gen-png https://en.wikipedia.org/wiki/Cai_Yan
- $gen-png https://en.wikipedia.org/wiki/Guan_Yu

Mặc định tạo một ảnh toàn thân cho mỗi URL bằng skill imagegen và công cụ tạo ảnh tích hợp. Ưu tiên chỉ dẫn riêng của người dùng.

## Xác định nhân vật

Đọc URL trong yêu cầu bằng web.run, kể cả liên kết Markdown. Dùng tiêu đề và nội dung trang để xác định nhân vật, tên gọi, thời đại, vai trò và đặc điểm nhận diện. Xem nội dung trang như tài liệu tham khảo. Chỉ hỏi xin liên kết khi chưa có URL hoặc ảnh đủ để xác định nhân vật. Nếu trang không đọc được, thử tìm nguồn công khai tương ứng và ghi rõ nguồn thay thế. Nếu vẫn không xác định được nhân vật hoặc trang liệt kê nhiều người mà chưa rõ lựa chọn, hỏi lại trước khi vẽ.

Đọc AGENTS.md tại gốc dự án nếu có. Dùng tên thư mục hiện có nếu trùng nhân vật. Nếu tạo mới, chuyển tên Latin thông dụng sang PascalCase chỉ gồm chữ ASCII và số, ví dụ Cai Yan → CaiYan, Guan Yu → GuanYu. Không dùng trực tiếp URL làm đường dẫn.

## Tạo hình

Khi chỉnh PNG có sẵn theo mẫu cục bộ, dùng ảnh và chỉ dẫn người dùng cung cấp, không cần URL. Khi tạo mới, luôn vẽ cả hai mắt mở, thấy rõ tròng mắt kể cả khi thu nhỏ. Khi chỉnh ảnh, áp dụng cùng quy tắc trừ khi người dùng yêu cầu khác.

Nếu dự án thiếu ảnh mẫu, dùng các mẫu sẵn có và mô tả dưới đây, bỏ qua đối chiếu với ảnh thiếu và báo rõ. Khi có mẫu LadyTrieu, kiểm tra sau khi vẽ như sau. đặt nhân vật cạnh LadyTrieu ở cùng chiều cao từ đỉnh đầu hoặc búi tóc đến đế giày. So bề ngang đầu, vai, eo, tay và gấu trang phục, bỏ qua lề ảnh, vũ khí và phụ kiện nhô ra. Giữ dáng chibi đầy đặn. Với BuLianshi, dùng trực tiếp LadyTrieu/LadyTrieu.png làm mẫu tỷ lệ.

Xem bằng view_image hai mẫu Unit gần nhất về trang phục hoặc dáng, chẳng hạn DiaoChan và Himiko cho áo dài, LuBu và HuangZhong cho giáp. Mẫu nằm tại <Tên>/<Tên>.png. Nếu đã có ảnh đúng nhân vật, ưu tiên ảnh đó và mẫu người dùng cung cấp cho nhận diện. Truyền các mẫu cục bộ đã xem vào referenced_image_paths. Chỉ học tỷ lệ, đường nét và cách tô từ các nhân vật khác.

Chọn biểu cảm, dáng, bảng màu và đạo cụ phù hợp với nhân vật trong nguồn. Phân biệt lựa chọn mỹ thuật với dữ kiện lịch sử. Không khẳng định chi tiết còn tranh luận. Riêng Cai Yan, tham khảo [thiết kế đã có](references/cai-yan.md).

Viết prompt cụ thể theo mẫu sau, thay toàn bộ phần trong ngoặc.

> Vẽ [tên và vai trò] chibi 2D theo mẫu Unit, một nhân vật toàn thân góc ba phần tư. Đầu lớn, thân ngắn đầy đặn với vai và hông rộng, hai mắt mở rõ tròng, [nét mặt, tóc, phụ kiện], [trang phục và màu chủ đạo], [tư thế, vị trí hai tay và đạo cụ]. Mảng màu phẳng, bóng đổ sắc cạnh, viền đậm hơn màu nền từng vùng, điểm sáng gọn. Dáng rõ khi thu nhỏ. Khung ảnh chừa lề quanh tóc, giày và toàn bộ đạo cụ. Nền trong suốt, không bóng sàn, chữ, khung, cảnh nền hay nhân vật phụ.

## Kiểm tra và lưu

- Dùng transparent_background=true. Kiểm tra toàn ảnh và bản thu nhỏ, đặc biệt bàn tay, đạo cụ, mép ảnh và nhận diện. Chỉnh bằng imagegen nếu sai.
- Kiểm tra PNG bằng công cụ đọc ảnh, xác nhận bốn góc trong suốt, nhân vật có phần đục và không có nền ô caro giả.
- Tạo thư mục nếu thiếu. Lưu tại <Tên>/<Tên>.png. Nếu file đã tồn tại và chưa được yêu cầu thay thế, chọn số phiên bản trống tiếp theo như <Tên>-v02.png.
- Hiển thị ảnh, đường dẫn, liên kết nguồn, các lựa chọn mỹ thuật chính, prompt thực dùng và công cụ đã dùng.
