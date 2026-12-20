---
name: rig
description: Rig và skin LadyZhenBody.fbx hoặc Body FBX trong dự án Unit theo Unity/Assets/Sample/Sample.prefab bằng Blender MCP. Dùng khi cần gắn xương và xuất FBX tương thích với Unit.
---

# Rig Body theo Sample.prefab

Dùng Blender MCP. Nếu mất kết nối, báo người dùng trước khi đổi cách làm. Đọc AGENTS.md và kiểm tra scene hiện tại, chỉ chạy ở Object Mode.

Thay hai chỗ giữ chỗ bằng đường dẫn tuyệt đối đến thư mục chứa SKILL.md này và thư mục dự án chứa Unity/. Với LadyZhen gốc, chạy đoạn sau bằng execute_blender_code. Script tạo scene tạm, đọc 43 Transform từ Sample/root trong prefab, bỏ qua nút Sample chứa Animator, căn tay về T-pose, chỉnh tỷ lệ thân, gán trọng số và xuất LadyZhen/Model/LadyZhenBody_Rigged.fbx cạnh texture. Giữ nguyên Head và file nguồn.

~~~python
from pathlib import Path
p = Path(r"<absolute-path-to-rig-skill>") / "scripts" / "rig.py"
params = {"PROJECT_ROOT": r"<absolute-project-root>"}
exec(compile(p.read_text(encoding='utf-8-sig'),str(p),'exec'),params)
~~~

Nếu đích đã có, đặt OUTPUT là đường dẫn tuyệt đối mới cạnh texture trong params, giữ PROJECT_ROOT. Chỉ dùng bản xuất sau khi có dòng Verified. Nếu lỗi sau khi xuất, coi file đó là bản chưa kiểm chứng.

Với Body khác hoặc nguồn đổi, dùng bản sao script. Kiểm tra các cụm mesh liên thông, kích thước, phía trái phải và tư thế trước khi viết lại fit và cập nhật kiểm tra hash, số đỉnh. Các chỉ số cụm và hệ số tay áo chỉ dành cho LadyZhen. Giữ nguyên thứ tự đỉnh, UV và vật liệu. Kiểm tra lại phép đổi trục nếu prefab đổi hệ tọa độ.

Sau khi nhập lại FBX, đối chiếu tên, cha, vị trí và hướng các xương, tổng trọng số từng đỉnh, UV, texture và chuyển động khi xoay khớp. Báo rõ thay đổi tỷ lệ, khả năng cần căn lại Head và phạm vi đã thử trong Unity.

## Xuất FBX cho Unity

Dùng Blender 3.6 với io_scene_fbx. Script chuyển dữ liệu mesh và xương sang Y-up, đặt FBX_SCALE_UNITS và gắn mesh dưới cùng nút Armature trong bảng kết nối FBX. Unity cần preserveHierarchy tắt để bỏ nút chung. Giữ nguyên .meta và GUID khi cập nhật FBX. Chỉ thay file đích sau khi kiểm tra bản thử. Nếu đổi phiên bản Blender, kiểm tra lại API nội bộ fbx_connections_elements và xác nhận hàm gốc được khôi phục trong finally.

Dùng Unity MCP kiểm tra bản nhập trong thư mục Assets của nhân vật (ví dụ Assets/LadyZhen). Đường dẫn từ Animator đến xương gốc phải là root, scale thế giới của xương và renderer bằng một khi nhân vật có scale một. So khớp vị trí, hướng và cha của 43 xương với Assets/Sample/Sample.prefab ở tư thế nghỉ. Kiểm tra texture và thân đứng theo Y.

Trong Assets/Sample/SampleScene.unity, chạy Play Mode với Animator hiện có. So từng xương với bản Sample.prefab tạm tại cùng thời điểm của các state Move, Attack và Die. Dùng BakeMesh để kiểm tra đỉnh thực sự chuyển động và kích thước không tăng bất thường. Thoát Play Mode nếu chính mình đã bật. Báo riêng lỗi hình ảnh hoặc phần chưa quan sát được.
