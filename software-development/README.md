# Phát triển phần mềm

## Advisor

Gọi [$advisor-implement](skills/advisor-implement/SKILL.md) để Main điều phối từ lập kế hoạch đến kiểm thử. Main chờ bạn duyệt kế hoạch trước khi sửa file.

| Skill riêng | Agent | Model |
| --- | --- | --- |
| [$plan](skills/plan/SKILL.md) | Planner | Astra 6.3 High |
| [$implement](skills/implement/SKILL.md) | Implementer | Luna 6 Medium |
| [$test](skills/test/SKILL.md) | Tester | Luna 6 Medium |
| [$advise](skills/advise/SKILL.md) | Advisor | Astra 6.3 High |

Sau khi cài plugin, sao chép bốn file TOML từ [agents](skills/advisor-implement/agents/) vào `~/.codex/agents/`. So sánh trước khi thay thế file trùng tên rồi mở phiên mới. Lệnh setup-agents bên dưới dành riêng cho các nhóm Unity.

### Cấu hình cá nhân

- Gộp các mục muốn dùng từ [config.toml](personal/config.toml) vào `~/.codex/config.toml`. Hai dòng đầu đặt Main mặc định là Luna Medium. Các tùy chọn khác gồm priority, giao diện và bộ nhớ. Bản chia sẻ bỏ qua đường dẫn máy, quyền tin cậy và tích hợp cục bộ.
- Gộp [AGENTS.md](personal/AGENTS.md) vào `~/.codex/AGENTS.md`. Để dùng đúng đường dẫn trong quy tắc toàn cục, chép thêm [advise](skills/advise/) vào `~/.codex/skills/advise/` hoặc sửa đường dẫn tới SKILL.md của plugin.

Chỉ Main gọi Advisor sau khi kiểm tra bằng chứng, các phương án đã thử và gộp yêu cầu trùng. Chỉ hỏi lại khi có bằng chứng mới. Planner dùng cùng model với Advisor nên chỉ đề nghị đánh giá độc lập cho quyết định rủi ro cao. Advisor chỉ tư vấn. Main quyết định.

## Cài đặt

```sh
codex plugin marketplace add Varian1218/ai-skill
codex plugin add software-development@toon-tiny
```

## Kích hoạt custom agents trong Codex local

Sau khi cài plugin, mở dự án đích và dùng lệnh setup-agents của bản tiết kiệm bên dưới nếu cần.

## Bản tiết kiệm

Gọi `$multi-agent-implement-feature-lite setup-agents` để cài thêm lite_developer, lite_qa và lite_reviewer. Cả ba dùng gpt-6-luna với effort lần lượt medium, high và high. Agent chính giữ model hiện tại. Skill hỏi trước khi tiếp tục nếu đọc được quota còn dưới 10%.

## Cách dùng

- `$multi-agent-implement-feature-lite` dành cho tính năng nhỏ và sửa lỗi đơn giản.

- [`$root-cause-first`](skills/root-cause-first/SKILL.md) tìm nguyên nhân và viết test tái hiện lỗi trước khi sửa.
- [`$review-last-diff`](skills/review-last-diff/SKILL.md) kiểm tra thay đổi vừa thực hiện và báo lỗi kèm bằng chứng.
- [`$update-agents`](skills/update-agents/SKILL.md) ghi lại quy ước đã xác minh vào AGENTS.md.

Ví dụ yêu cầu trong Codex

```text
$root-cause-first Sửa lỗi giỏ hàng mất sản phẩm khi tải lại trang.
$review-last-diff Kiểm tra bản sửa vừa rồi, chú ý trường hợp mất kết nối.
$update-agents Ghi lại cách chạy test của dự án.
```
