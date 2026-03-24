from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from urllib.parse import urlencode
from .models import Registration
import requests
import json
import logging

logger = logging.getLogger(__name__)

# ============================================================
# Cấu hình (có thể chuyển vào settings.py sau)
# ============================================================
WEBHOOK_URL = "https://vpsn8n.anhlaptrinh.vn/webhook/registration-notification11111mmmmm11"
ZALO_WEBHOOK_URL = WEBHOOK_URL
PAYMENT_CODE = "OPENCLAW343"
COURSE_NAME = "OpenClaw – Ra lệnh, AI làm việc trên máy tính thay bạn"
COURSE_AMOUNT = "1,480,000 VNĐ"

# Thông tin email thông báo
NOTIFY_EMAIL = "nhuanlaptrinh@gmail.com"
NOTIFY_NAME = "Anh Lập Trình"


def index(request):
    """Trang chủ"""
    return render(request, 'trolyai/index.html')


def thanhtoan(request):
    """Trang thanh toán - nhận dữ liệu từ context (Python), không dùng JS URL params"""
    context = {
        'customer_name': request.GET.get('name', ''),
        'customer_email': request.GET.get('email', ''),
        'customer_phone': request.GET.get('phone', ''),
        'payment_code': request.GET.get('code', PAYMENT_CODE),
        'course_amount': COURSE_AMOUNT,
    }
    return render(request, 'trolyai/thanhtoan.html', context)


@require_POST
def register(request):
    """
    Xử lý đăng ký HOÀN TOÀN bằng Python:
    1. Validate dữ liệu
    2. Lưu vào database
    3. Gửi email thông báo (Python SMTP)
    4. Gửi webhook n8n / Zalo Bot (Python requests)
    5. Redirect sang trang thanh toán
    """
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    phone = request.POST.get('phone', '').strip()
    url = request.POST.get('url', request.META.get('HTTP_REFERER', 'Không xác định'))
    origin_url = request.POST.get('origin_url', 'Không xác định')

    # ---- 1. Validate ----
    errors = []
    if not name:
        errors.append('Vui lòng nhập họ tên.')
    if not email:
        errors.append('Vui lòng nhập email.')
    elif '@' not in email or '.' not in email:
        errors.append('Email không hợp lệ.')
    if not phone:
        errors.append('Vui lòng nhập số điện thoại.')
    elif not phone.replace(' ', '').isdigit() or len(phone.replace(' ', '')) < 10:
        errors.append('Số điện thoại không hợp lệ.')

    if errors:
        # Trả về trang chủ với thông báo lỗi
        for error in errors:
            messages.error(request, error)
        return render(request, 'trolyai/index.html')

    # ---- 2. Lưu vào database ----
    registration = Registration.objects.create(
        name=name,
        email=email,
        phone=phone or 'Không có'
    )
    logger.info(f"Đăng ký mới: {name} - {email} - {phone}")

    # ---- 3. Gửi email thông báo (Python) ----
    _send_email_notification(name, email, phone, url, origin_url)

    # ---- 4. Gửi webhook n8n / Zalo Bot (Python) ----
    _send_webhook_notification(name, email, phone, url, origin_url)

    # ---- 5. Redirect sang trang thanh toán ----
    params = urlencode({
        'name': name,
        'email': email,
        'phone': phone,
        'code': PAYMENT_CODE,
    })
    return redirect(f'/thanhtoan/?{params}')


def _send_email_notification(name, email, phone, url, origin_url):
    """Gửi email thông báo có đăng ký mới - hoàn toàn bằng Python"""
    try:
        subject = f"[Đăng ký mới] {name} - {COURSE_NAME}"
        message = (
            f"Có đăng ký mới từ website:\n\n"
            f"Họ tên: {name}\n"
            f"Email: {email}\n"
            f"Số điện thoại: {phone}\n"
            f"URL Đăng ký: {url}\n"
            f"Mã thanh toán: {PAYMENT_CODE}\n"
            f"Số tiền: {COURSE_AMOUNT}\n"
            f"Khóa học: {COURSE_NAME}\n"
            f"Origin URL: {origin_url}\n"
        )
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL if hasattr(settings, 'DEFAULT_FROM_EMAIL') else None,
            recipient_list=[NOTIFY_EMAIL],
            fail_silently=True,
        )
        logger.info(f"Email thông báo đã gửi cho {NOTIFY_EMAIL}")
    except Exception as e:
        logger.warning(f"Không gửi được email thông báo: {e}")


def _send_webhook_notification(name, email, phone, url, origin_url):
    """Gửi thông báo qua webhook n8n / Zalo Bot - hoàn toàn bằng Python"""
    payload = {
        "name": name,
        "email": email,
        "phone": phone or "Không có",
        "payment_code": PAYMENT_CODE,
        "amount": COURSE_AMOUNT,
        "course_name": COURSE_NAME,
        "source": "Website Anh Lập Trình (Django)",
        "url": url,
        "origin_url": origin_url
    }

    try:
        response = requests.post(WEBHOOK_URL, json=payload, timeout=10)
        logger.info(f"Webhook Response: {response.status_code} - {response.text}")
    except requests.Timeout:
        logger.warning("Webhook timeout")
    except Exception as e:
        logger.warning(f"Webhook error: {e}")
