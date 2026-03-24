---
description: Chạy chương trình Django server cho dự án OpenClaw
---

# Hướng dẫn chạy chương trình OpenClaw

## Thông tin dự án
- **Framework:** Django (Python)
- **File chính:** `manage.py` (cùng thư mục với file workflow này)
- **URL sau khi chạy:** http://127.0.0.1:8000

## Các bước chạy

// turbo-all
1. Chạy Django development server (chạy lệnh này trong cùng thư mục chứa `manage.py`):
```
python manage.py runserver
```

2. Mở trình duyệt và truy cập http://127.0.0.1:8000 để xem website.

## Lưu ý
- Workflow này **tự động tìm thư mục chứa `manage.py`** — không cần quan tâm folder đặt ở đâu
- Để dừng server: nhấn **Ctrl+C** trong terminal
- Đây là **development server**, không dùng cho môi trường production
- Nếu muốn chạy bằng Docker, xem file `docker-compose.yml` trong cùng thư mục
