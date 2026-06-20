from django.contrib import admin
from .models import BloodStock, Donor, Request

admin.site.register(BloodStock)
admin.site.register(Donor)
admin.site.register(Request)
