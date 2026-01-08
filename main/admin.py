from django.contrib import admin
from .models import *

class IncorrectInline(admin.StackedInline):
    model = Incorrect
    extra = 1

class CourseAdmin(admin.ModelAdmin):
    inlines = [IncorrectInline]
    pass

class InstructorAdmin(admin.ModelAdmin):
    pass

admin.site.register(Correct, CourseAdmin)
admin.site.register(Incorrect, InstructorAdmin)
# Register your models here.
