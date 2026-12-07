from django.contrib import admin

from .models import Artisan, CharityOrganization, Course, Enrollment

admin.site.register(CharityOrganization)
admin.site.register(Artisan)
admin.site.register(Course)
admin.site.register(Enrollment)
