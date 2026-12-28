from accounts.models import otp_Code
from datetime import  timedelta
from django.utils import timezone

def expired_otp_cods():
    expired_time= timezone.now - timedelta(minutes=2)
    otp_Code.objects.filter(created_at__lt= expired_time).delete