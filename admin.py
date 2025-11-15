from django.contrib import admin
from .models import student
from .models import subject
from .models import enrollment

admin.site.register(student)
admin.site.register(subject)
admin.site.register(enrollment)
