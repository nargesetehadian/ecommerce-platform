from django.core.management.base import BaseCommand
from accounts.models import otp_Code
from datetime import datetime , timedelta
import pytz

class Command(BaseCommand):
    help= "remove all exoired otp codes"
    def handle(self , *args , **kwargs):
        expired_time= datetime.now(tz=pytz.timezone('asia/tehran')) - timedelta(minutes=2)
        otp_Code.objects.filter(created_at__lt= expired_time).delete
        self.stdout.write(self.style.SUCCESS("all expired orp codes removed."))