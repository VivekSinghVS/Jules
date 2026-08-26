from django.contrib import admin
from .models import Hardware, Server, Backup, Mobile, SIM, ServiceRequest, RemoteSupport

admin.site.register(Hardware)
admin.site.register(Server)
admin.site.register(Backup)
admin.site.register(Mobile)
admin.site.register(SIM)
admin.site.register(ServiceRequest)
admin.site.register(RemoteSupport)
