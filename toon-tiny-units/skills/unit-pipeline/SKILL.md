---
name: unit-pipeline
description: Tạo nhân vật Unit từ URL hoặc tiếp tục từ bước bất kỳ đến scene Unity có Animator. Dùng khi gọi $unit-pipeline, kể cả khi chỉ định skill bắt đầu như $unit-pipeline $unit3d DiaoChan.
---

# Tạo nhân vật Unit từ URL hoặc tiếp tục từ bước đã chọn

## Cách gọi

Chạy toàn bộ bằng `$unit-pipeline https://en.wikipedia.org/wiki/Cai_Yan` hoặc chọn điểm bắt đầu bằng `$unit-pipeline $<bước> <đầu vào>`. Skill thứ hai chỉ định bước đầu tiên của cùng một lần chạy. Thực hiện bước đó đúng một lần rồi tự chuyển qua các bước còn lại theo thứ tự đến hết bước 5. Không tự chạy lại các bước trước điểm bắt đầu.

Để chọn một nhân vật cụ thể, dùng `$unit-pipeline <tên nhân vật> <URL>`. Khi không có skill thứ hai, lấy toàn bộ phần tên trước URL hoặc liên kết Markdown làm tên nhân vật, kể cả khi tên có nhiều từ. Không cần dấu ngoặc kép. Chạy đủ bước 1–5 chỉ cho người được chỉ định. Nếu chưa xác định được người đó từ nguồn, hỏi lại trước khi tạo ảnh.

| Ví dụ | Đầu vào cần kiểm tra | Các bước chạy |
|---|---|---|
| `$unit-pipeline Da Qiao https://en.wikipedia.org/wiki/Two_Qiaos` | Chỉ chọn Da Qiao trong bài về hai chị em, thư mục mới là `DaQiao/` | 1–5 |
| `$unit-pipeline $gen-png https://en.wikipedia.org/wiki/Cai_Yan` | URL nguồn | 1–5 |
| `$unit-pipeline $gen-a-pose DiaoChan` | `DiaoChan/DiaoChan.png` | 2–5 |
| `$unit-pipeline $unit3d DiaoChan` | `DiaoChan/A-Pose/` đủ Front, Back, Left và Right dạng PNG | 3–5 |
| `$unit-pipeline $rig DiaoChan` | `DiaoChan/Model/DiaoChanBody.fbx`, Head, atlas và `Unity/Assets/Sample/Sample.prefab` | 4–5 |
| `$unit-pipeline $setup-unity DiaoChan` | Prefab đúng phiên bản hoặc `DiaoChan/Model/DiaoChanBody_Rigged.fbx` | 5 |

Ở bước 2–5, dùng tên thư mục nhân vật N tại gốc dự án hiện tại hoặc đường dẫn đầu vào cụ thể. Ưu tiên đường dẫn được chỉ định, giữ tên N khi dùng `N/Versions/v02/`. Kiểm tra sản phẩm có sẵn thay cho đầu ra của bước liền trước. Nếu thiếu hoặc sai đầu vào, báo tệp cần bổ sung và bước cần chạy để tạo lại. Nếu có nhiều phiên bản phù hợp mà chưa xác định được bản cần dùng, hỏi người dùng chọn. Chỉ yêu cầu URL khi bắt đầu ở bước 1.

Đọc AGENTS.md ở gốc dự án nếu có. Tính đường dẫn tài sản từ gốc dự án, đường dẫn skill từ thư mục chứa SKILL.md này. Nếu thiếu URL và chưa có yêu cầu tiếp tục từ sản phẩm có sẵn, hỏi liên kết. Với nhiều URL, xử lý riêng từng nhân vật. Đọc SKILL.md tương ứng trước mỗi bước và thực hiện đầy đủ các kiểm tra của skill đó. Lệnh chạy toàn bộ bao gồm cả dựng hình, rig và thiết lập scene Unity. Tự chuyển bước khi đạt yêu cầu.

## Thứ tự thực hiện

1. [$gen-png](../gen-png/SKILL.md) nhận URL kèm tên nhân vật nếu người dùng đã chỉ định. Ghi lại tên thư mục N và đường dẫn PNG thực tế sau khi kiểm tra ảnh. Dùng nguyên tên N cho mọi bước kể cả khi ảnh có hậu tố phiên bản.
2. [$gen-a-pose](../gen-a-pose/SKILL.md) nhận chính PNG vừa tạo. Truyền rõ đường dẫn để tránh dùng ảnh mặc định. Kiểm tra Front trước khi tạo Back, Left và Right. Đối chiếu cả bốn PNG trong A-Pose/ với nhau và với ảnh nguồn.
3. [$unit3d](../unit3d/SKILL.md) nhận đúng thư mục A-Pose/ vừa kiểm tra. Dùng Blender MCP dựng khoảng 3.000 đỉnh tổng cộng. Lưu Head và Body riêng dưới Model/ với từng cặp BLEND và FBX, atlas N_Texture.png và ảnh kiểm tra trong Preview/ của nhân vật. Xác nhận hai phần khớp khi nhập lại.
4. [$rig](../rig/SKILL.md) nhận Model/NBody.fbx vừa xuất và Unity/Assets/Sample/Sample.prefab. Giữ nguyên Head và Body nguồn. Chỉ dùng script LadyZhen nguyên bản khi đúng mesh gốc. Với mesh khác, điều chỉnh bản sao theo hình học thực tế. Xuất Model/NBody_Rigged.fbx cạnh atlas. Kiểm tra lại 43 xương, skin, biến dạng, texture và độ khớp với Head sau khi căn dáng. Dùng Unity MCP kiểm tra trong thư mục Assets/N và Assets/Sample/SampleScene.unity theo skill rig, gồm Move, Attack và Die. Bảo toàn scene, GUID và tài sản khác.
5. [$setup-unity](../setup-unity/SKILL.md) nhận tên N và đường dẫn thực tế của model vừa kiểm tra ở bước 4. Dùng prefab đủ Head và Body nếu có đúng phiên bản, nếu không thì dùng NBody_Rigged.fbx và báo rõ scene chỉ có Body. Dùng Unity MCP ở Edit Mode để tạo hoặc cập nhật scene riêng Unity/Assets/{N}/{N}.unity, đặt model và cấu hình Animator. Sau khi lưu, kiểm tra instance, camera, Animator, Avatar, controller và Console theo skill.

## Phiên bản và xử lý lỗi

- Nếu có đầu ra cũ cần giữ, dùng một thư mục phiên bản trống như N/Versions/v02/ cho cả bộ mới. Sao chép nguyên PNG mới vào đó làm đầu vào A-pose, giữ tên cơ sở N cho model. Luôn truyền đường dẫn thực tế giữa các bước.
- Sửa và kiểm tra lại bước lỗi trước khi dùng kết quả. Khi tiếp tục, xác nhận đúng nhân vật, phiên bản và đầu vào của từng bước đã xong. Làm lại các bước phụ thuộc nếu nguồn thay đổi.
- Nếu Blender MCP mất kết nối, báo người dùng trước khi đổi phương pháp. Nếu thiếu Unity MCP, hoàn tất kiểm tra Blender có thể thực hiện và ghi rõ các kiểm tra Unity còn thiếu ở bước 4 và bước 5 chưa thực hiện.
- Tổng hợp một lần khi kết thúc. Hiển thị PNG và preview, liên kết nguồn, prompt, công cụ, bốn góc, model, texture, FBX đã rig và scene Unity. Báo asset trong scene, cấu hình Animator và lỗi còn lại. Chỉ xác nhận animation chạy trong scene riêng nếu đã thử Play Mode ở scene đó. Báo số đỉnh và tam giác từng phần và tổng, sai khác, phần suy đoán, kết quả Blender và Unity riêng. Nếu bị chặn, chỉ rõ bước cần tiếp tục và tệp đã kiểm tra gần nhất.
