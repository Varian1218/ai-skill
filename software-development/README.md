# Phát triển phần mềm

## Advisor

Gọi [$advisor-implement](skills/advisor-implement/SKILL.md) để Main điều phối từ lập kế hoạch đến kiểm thử. Main chờ bạn duyệt kế hoạch trước khi sửa file.

| Skill riêng | Agent | Model |
| --- | --- | --- |
| [$plan](skills/plan/SKILL.md) | Planner | Astra 6.3 High |
| [$implement](skills/implement/SKILL.md) | Implementer | Luna 6 Medium |
| [$review](skills/review/SKILL.md) | Reviewer | Luna 6 Medium |
| [$debug](skills/debug/SKILL.md) | Debugger | Luna 6 Medium |
| [$advise](skills/advise/SKILL.md) | Advisor | Astra 6.3 High |

Sau khi cài plugin, sao chép năm file TOML từ [agents](skills/advisor-implement/agents/) vào `~/.codex/agents/`. So sánh trước khi thay thế file trùng tên rồi mở phiên mới. Lệnh setup-agents bên dưới dành riêng cho các nhóm Unity.

### Cấu hình cá nhân

- Gộp các mục muốn dùng từ [config.toml](personal/config.toml) vào `~/.codex/config.toml`. Hai dòng đầu đặt Main mặc định là Luna Medium. Các tùy chọn khác gồm priority, giao diện và bộ nhớ. Bản chia sẻ bỏ qua đường dẫn máy, quyền tin cậy và tích hợp cục bộ.
- Gộp [AGENTS.md](personal/AGENTS.md) vào `~/.codex/AGENTS.md`. Để dùng đúng đường dẫn trong quy tắc toàn cục, chép thêm [advise](skills/advise/) vào `~/.codex/skills/advise/` hoặc sửa đường dẫn tới SKILL.md của plugin.

Chỉ Main gọi Advisor sau khi kiểm tra bằng chứng, các phương án đã thử và gộp yêu cầu trùng. Chỉ hỏi lại khi có bằng chứng mới. Planner dùng cùng model với Advisor nên chỉ đề nghị đánh giá độc lập cho quyết định rủi ro cao. Advisor chỉ tư vấn. Main quyết định.

## Cài đặt

```sh
codex plugin marketplace add Varian1218/ai-skill
codex plugin add software-development@toon-tiny
```

## Cách dùng


- [`$debug`](skills/debug/SKILL.md) tìm nguyên nhân và viết test tái hiện lỗi trước khi sửa.
- [`$review`](skills/review/SKILL.md) kiểm tra thay đổi vừa thực hiện và báo lỗi kèm bằng chứng.
- [`$update-agents`](skills/update-agents/SKILL.md) ghi lại quy ước đã xác minh vào AGENTS.md.

Ví dụ yêu cầu trong Codex

```text
$debug Sửa lỗi giỏ hàng mất sản phẩm khi tải lại trang.
$review Kiểm tra bản sửa vừa rồi, chú ý trường hợp mất kết nối.
$update-agents Ghi lại cách chạy test của dự án.
```
