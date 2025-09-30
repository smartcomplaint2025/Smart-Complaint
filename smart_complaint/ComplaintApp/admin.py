from django.contrib import admin

from ComplaintApp.models import *

# Register your models here.
admin.site.register(LoginModel)
admin.site.register(Users)
admin.site.register(Authority)
admin.site.register(Complaint)
admin.site.register(ComplaintToAuthority)
admin.site.register(AssignTable)
admin.site.register(Feedback)
