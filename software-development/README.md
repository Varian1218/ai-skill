# Phát triển phần mềm

## Cài đặt

```sh
codex plugin marketplace add Varian1218/ai-skill
codex plugin add software-development@toon-tiny
```

## Cách dùng

- [`$root-cause-first`](skills/root-cause-first/SKILL.md) tìm nguyên nhân và viết test tái hiện lỗi trước khi sửa.
- [`$review-last-diff`](skills/review-last-diff/SKILL.md) kiểm tra thay đổi vừa thực hiện và báo lỗi kèm bằng chứng.
- [`$update-agents`](skills/update-agents/SKILL.md) ghi lại quy ước đã xác minh vào AGENTS.md.
- [`$implement-feature`](skills/implement-feature/SKILL.md) phân công lập trình, kiểm thử độc lập và review cho dự án Unity.

Ví dụ yêu cầu trong Codex

```text
$root-cause-first Sửa lỗi giỏ hàng mất sản phẩm khi tải lại trang.
$review-last-diff Kiểm tra bản sửa vừa rồi, chú ý trường hợp mất kết nối.
$update-agents Ghi lại cách chạy test của dự án.
$implement-feature Sửa lỗi nhận thưởng hai lần khi nhấn nhanh trong Unity và viết test hồi quy.
```
