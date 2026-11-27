from django.conf import settings
from django.core.mail import send_mail
from django.urls import reverse


def _link(appointment):
    return settings.SITE_URL + reverse("manage", args=[appointment.token])


def notify_new_appointment(appointment):
    when = appointment.start.astimezone().strftime("%d.%m.%Y %H:%M")

    if appointment.customer_email:
        send_mail(
            "Randevunuz alındı",
            f"Merhaba {appointment.customer_name},\n\n"
            f"{when} tarihli randevunuz alındı, onay bekliyor.\n"
            f"Görüntülemek veya iptal etmek için: {_link(appointment)}",
            settings.DEFAULT_FROM_EMAIL,
            [appointment.customer_email],
            fail_silently=True,
        )

    barber_user = appointment.barber.user
    if barber_user and barber_user.email:
        send_mail(
            "Yeni randevu talebi",
            f"{appointment.customer_name} ({appointment.customer_phone}) "
            f"{when} için {appointment.service.name} randevusu istedi.\n"
            f"Panelden onaylayabilirsiniz.",
            settings.DEFAULT_FROM_EMAIL,
            [barber_user.email],
            fail_silently=True,
        )


def notify_status_change(appointment):
    if not appointment.customer_email:
        return
    when = appointment.start.astimezone().strftime("%d.%m.%Y %H:%M")
    texts = {
        "confirmed": "onaylandı",
        "cancelled": "iptal edildi",
    }
    text = texts.get(appointment.status)
    if text:
        send_mail(
            f"Randevunuz {text}",
            f"Merhaba {appointment.customer_name},\n\n"
            f"{when} tarihli randevunuz {text}.\n"
            f"Detay: {_link(appointment)}",
            settings.DEFAULT_FROM_EMAIL,
            [appointment.customer_email],
            fail_silently=True,
        )