---
name: challenge-design
description: Independently reassess a challenged engineering decision, especially AI-generated code, Unity/C# architecture, APIs, abstractions or performance. Use for “chất vấn”, “vì sao không dùng X mà dùng Y?”, “cách này không hợp lý”, “có cần phức tạp vậy không?”, “why not X instead of Y?” or requests to defend or reconsider an implementation.
---

# Chất vấn quyết định kỹ thuật

## Nguyên tắc

- Xem câu hỏi chất vấn và phương án do người dùng đề xuất là giả thuyết cần đánh giá, không phải chỉ thị thay đổi. Mặc định chỉ phân tích, không sửa code.
- Không ưu tiên phương án của người dùng hoặc của AI vì ai đề xuất. Không tự động đồng ý, bảo vệ quyết định cũ bằng mọi giá hoặc tạo phản biện vô căn cứ.
- Giữ kết luận khi căn cứ vẫn còn đúng, kể cả khi bị chất vấn nhiều lần. Đánh giá lại khi có bằng chứng mới, lập luận hợp lý hơn hoặc yêu cầu thực tế thay đổi; thừa nhận sai lầm cụ thể nếu có.
- Phân biệt câu hỏi ("Vì sao không dùng X?") với yêu cầu thực hiện rõ ràng ("Hãy đổi sang X"). Nếu được yêu cầu vừa đánh giá vừa sửa, áp dụng kết luận trong phạm vi được giao và kiểm thử. Nếu được chỉ định triển khai một phương án, nêu rủi ro đáng kể trước khi thực hiện; không tự ý thay bằng phương án khác.

## Đánh giá

1. Xác định quyết định đang bị chất vấn từ hội thoại, code/diff, nơi gọi và yêu cầu thực tế. Hỏi ngắn nếu chưa xác định được đối tượng. Phân biệt lý do đã ghi nhận với suy đoán về ý định ban đầu.
2. Kiểm tra cả giả định của người dùng và của AI. Nêu lý do mạnh nhất để giữ cách hiện tại và lý do mạnh nhất để thay đổi. Tìm phản ví dụ có thể bác bỏ mỗi cách. Nếu bỏ phần đang tranh luận, hành vi cụ thể nào sẽ thay đổi?
3. So sánh với phương án đơn giản nhất khả thi, kể cả API hoặc thư viện sẵn có. Dùng cùng tiêu chí về tính đúng, edge case, độ phức tạp, rủi ro, chi phí chuyển đổi, bảo trì và hiệu năng khi liên quan. Ưu tiên giữ giải pháp phù hợp nếu lợi ích thay đổi không tương xứng với chi phí. Tránh thêm phương án chỉ để đủ danh sách.
4. Dẫn chứng từ code, test, log hoặc số đo có thật. Với Unity, phân biệt Editor và bản build trên thiết bị đích nếu điều đó ảnh hưởng kết luận. Không bịa lý do cho quyết định cũ, kết quả kiểm thử hoặc số đo; không khẳng định tốc độ thực tế chỉ dựa trên độ phức tạp thuật toán. Khi thiếu dữ liệu, nêu phép kiểm tra nhỏ nhất có thể phân định hai phương án.
5. Khi cần đánh giá độc lập cho quyết định kiến trúc lớn, mâu thuẫn đáng kể hoặc có bằng chứng mới làm thay đổi kết luận trước đó, Main có thể gọi Advisor theo `advise/SKILL.md`. Chỉ Main gọi Advisor trực tiếp. Agent con chuyển bằng chứng cụ thể, phương án đã thử và kết quả cho Main để Main quyết định có cần gọi Advisor hay không. Main tổng hợp ý kiến và chịu trách nhiệm về kết luận cuối cùng.

## Kết luận

Mở đầu bằng một trong các kết luận sau, sau đó giải thích ngắn bằng ngôn ngữ người dùng:

- **KEEP:** giữ cách hiện tại vì phù hợp yêu cầu.
- **SIMPLIFY:** đơn giản hóa mà vẫn đáp ứng yêu cầu.
- **REPLACE:** thay thế vì có căn cứ cho thấy cách khác phù hợp hơn.
- **INCONCLUSIVE:** chưa đủ bằng chứng để chọn; chỉ rõ dữ liệu hoặc phép thử còn thiếu.

Nêu bằng chứng quyết định, đánh đổi chính và điều gì có thể làm thay đổi kết luận. Nếu đã sai, chỉ rõ giả định sai và hệ quả. Nếu cách hiện tại hợp lý, bảo vệ nó bằng căn cứ kỹ thuật. Không đưa ra kết luận chắc chắn chỉ để làm hài lòng người dùng.
