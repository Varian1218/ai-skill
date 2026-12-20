---
name: setup-unity
description: Tạo hoặc cập nhật scene riêng cho nhân vật trong dự án Unit, đặt model vào scene và thêm Animator. Dùng khi người dùng yêu cầu setup Unity cho model hoặc chuẩn bị scene xem nhân vật. Không dùng cho yêu cầu chỉ dựng mesh hoặc rig FBX.
---

# Setup Unity

Đọc AGENTS.md và dùng Unity MCP để kiểm tra đúng project Unity/ trong dự án hiện tại ở Edit Mode. Lấy tên nhân vật N từ yêu cầu hoặc model đang được nhắc tới, bỏ hậu tố Body_Rigged và phần mở rộng. Nếu còn nhiều lựa chọn ngang nhau, hỏi tên model.

## Chuẩn bị

- Lưu scene ở Unity/Assets/{N}/{N}.unity, tương ứng Assets/{N}/{N}.unity trong Editor. Đây là đường dẫn Unity cho yêu cầu Unity/{N}/{N}.scene. Tham khảo Assets/BuLianshi/BuLianshi.unity nếu có.
- Dùng model được chỉ định. Mặc định tìm Assets/{N}/{N}Body_Rigged.fbx hoặc prefab hoàn chỉnh tương ứng nếu có cả Head và Body. Nếu chỉ có nguồn ở {N}/Model, sao chép FBX cùng texture cần thiết vào Assets/{N}, giữ cấu trúc tương đối và import. Giữ nguyên nguồn, asset có sẵn và GUID. Báo rõ nếu chỉ có Body. Nếu thiếu model, dừng trước khi tạo scene.

## Tạo và lưu

1. Giữ nguyên các scene đang mở và thay đổi chưa lưu. Mở scene đích theo chế độ additive nếu chưa mở. Nếu chưa có file, tạo scene additive với camera và ánh sáng mặc định. Nếu scene đích có thay đổi chưa lưu của người dùng, hỏi trước khi lưu chung.
2. Tìm instance theo asset nguồn trong scene đích. Dùng lại nếu có, nếu thiếu thì dùng PrefabUtility.InstantiatePrefab với scene đích. Đặt instance mới ở gốc tọa độ, rotation identity và scale một. Giữ liên kết prefab. Với scene mới, căn camera theo bounds renderer để thấy trọn nhân vật từ trước.
3. Dùng lại Animator trên đối tượng điều khiển bộ xương hoặc thêm UnityEngine.Animator nếu thiếu. Với Body_Rigged, đặt trên GameObject cha trực tiếp của xương root. Tránh Animator lồng nhau. Giữ cấu hình hợp lệ đã có. Khi cần, gán Avatar hợp lệ từ chính FBX và dùng Assets/Animations/Champion/Champion.controller cho rig tương thích Sample. Tắt Apply Root Motion cho Animator mới. Nếu thiếu Avatar hoặc controller tương thích, vẫn thêm Animator và báo trường còn trống.
4. Ghi nhận prefab overrides, đánh dấu scene đã thay đổi và lưu riêng scene đích bằng EditorSceneManager.SaveScene. Không ghi đè scene mẫu hay sửa prefab nguồn.

## Kiểm tra

Mở lại scene vừa lưu nếu chính mình tạo hoặc mở. Nếu scene đã mở từ trước, kiểm tra tại chỗ và xác nhận lưu thành công. Xác minh đúng instance, renderer hiển thị trong camera, Animator trên đúng nút, Avatar và controller được giữ sau khi lưu. Kiểm tra Console. Trả đường dẫn scene, tên asset, cấu hình Animator và lỗi còn lại. Chỉ xác nhận animation chạy nếu đã thử Play Mode.
