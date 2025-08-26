from django.contrib import admin #type: ignore
from .models import Record #type: ignore

# Register your models here.
admin.site.register(Record)