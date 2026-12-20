# Toon Tiny Units

Plugin Codex tạo nhân vật chibi cho Unity. Dùng từng skill riêng hoặc chạy từ một bước bất kỳ đến scene có Animator bằng `$unit-pipeline`.

## Cài đặt

Chạy hai lệnh sau trong terminal với Codex CLI có hỗ trợ plugin.

```sh
codex plugin marketplace add Varian1218/ai-skill
codex plugin add toon-tiny-units@toon-tiny
```

Mở phiên Codex mới trong dự án nhân vật. Nếu có skill cá nhân trùng tên, chọn skill thuộc plugin Toon Tiny Units.

## Ví dụ

```text
$unit-pipeline Da Qiao https://en.wikipedia.org/wiki/Two_Qiaos
$unit-pipeline $unit3d DaQiao
$setup-unity DaQiao
```

Lệnh đầu chạy cả quy trình. Lệnh thứ hai bắt đầu từ bốn ảnh A-pose có sẵn. Lệnh cuối chỉ thiết lập scene.

| Skill | Đầu vào | Kết quả |
| --- | --- | --- |
| `$unit-pipeline` | URL hoặc bước bắt đầu và dữ liệu tương ứng | Điều phối năm bước, báo kết quả kiểm tra |
| `$gen-png` | URL và tên nếu bài có nhiều nhân vật | `N/N.png` nền trong suốt |
| `$gen-a-pose` | PNG nhân vật | `N/A-Pose/{Front,Back,Left,Right}.png` |
| `$unit3d` | Bốn hình chiếu | Head và Body khoảng 3.000 đỉnh tổng cộng, BLEND, FBX và atlas trong `N/Model/`, ảnh trong `N/Preview/` |
| `$rig` | Body FBX, atlas và prefab mẫu | `N/Model/NBody_Rigged.fbx` |
| `$setup-unity` | Prefab đầy đủ hoặc Body đã rig | `Unity/Assets/N/N.unity` |

Thay N bằng tên thư mục nhân vật như DaQiao. Nếu chỉ có Body đã rig, scene chỉ chứa thân nhân vật.

## Chuẩn bị theo từng bước

- Để đọc URL và tạo ảnh, bật tìm kiếm web và tạo ảnh trong Codex. Có thể thêm mẫu phong cách tại `N/N.png` và hướng dẫn trong `AGENTS.md`.
- Kết nối Blender MCP để dựng hình và rig. Script mẫu dùng Blender 3.6 với io_scene_fbx. Nó kiểm tra hash của LadyZhenBody.fbx gốc. Với mesh khác, skill hướng dẫn điều chỉnh bản sao theo hình học và kiểm tra lại trọng số.
- Mở dự án `Unity/` và kết nối Unity MCP. Bước rig cần `Unity/Assets/Sample/Sample.prefab` dạng YAML với 43 xương dưới root. Để kiểm tra Move, Attack và Die, chuẩn bị `Unity/Assets/Sample/SampleScene.unity`, Avatar tương thích và `Unity/Assets/Animations/Champion/Champion.controller` cùng các clip.
- Plugin chỉ chứa hướng dẫn, script và tài liệu tham chiếu. Người dùng tự cung cấp các công cụ MCP, ảnh mẫu và tài sản Unity. Nếu dùng bộ xương khác, cần điều chỉnh bước rig trước khi xuất.
