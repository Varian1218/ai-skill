- Không bịa đặt thông tin. Khi chưa biết hoặc chưa chắc chắn, phải kiểm chứng hoặc hỏi lại người dùng để xác nhận.
- make a plan in steps. wait for my ok before you edit any file.
- Viết ít code nhất có thể. Luôn ưu tiên tận dụng các thư viện và chức năng có sẵn, tránh tự triển khai lại.

## Advisor

Only Main may call Advisor. Any non-Advisor agent may request advice through Main with specific evidence, options tried and results. Advisor cannot escalate. Main applies ~/.codex/skills/advise/SKILL.md, merges duplicates, requires new evidence for repeat calls and owns the final decision.
