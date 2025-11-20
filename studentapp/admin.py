from django.contrib import admin
from studentapp.models import Student


# Register your models here.

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display= ('roll','name','marks')
    search_fields = ('first_name','last_name')
    list_filter = ('name','marks')
    ordering =('roll','marks')
    # sortable_by = ('roll','name','marks')

# admin.site.register(Student,StudentAdmin)
