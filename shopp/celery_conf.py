from celery import Celery
from datetime import timedelta
import os

os.environ.setdefault("DJANGO_SETTING_MODULE" , "shopp.settings")

celery_app= Celery('shopp')
celery_app.autodiscover_tasks()

celery_app.conf.broker_url= "amqp//:rabbitmq"
celery_app.conf.result_backend= "rpc//:"
celery_app.conf.task_serializer= "json"
celery_app.conf.resualt_serializer= "pickle"
celery_app.conf.accept_content= ["json","pickle"]
celery_app.conf.resualt_expires= timedelta(days=1)
celery_app.conf.worker_prefetch_multiplier= 4
celery_app.conf.task_always_eager= False