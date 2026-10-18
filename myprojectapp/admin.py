
# Register your models here.
from django.contrib import admin


from django.contrib import admin
from .models import customer, Workers,assigned_Work,WorkStartDetails,WorkerProgressDetails, Notification,AdminSettings

admin.site.register(customer)
admin.site.register(Workers)
admin.site.register(assigned_Work)
admin.site.register(WorkStartDetails)
admin.site.register(WorkerProgressDetails)
admin.site.register(Notification)
admin.site.register(AdminSettings)


