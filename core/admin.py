
from django.contrib import admin

from .models import (
    StudentProfile,
    SuperAdminProfile,
    Course,
)


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'phone',
        'course',
        'approval_status',
        'registration_date',
    )

    list_filter = (
        'approval_status',
        'course',
    )

    search_fields = (
        'user__username',
        'phone',
        'course',
    )

    list_editable = ('approval_status',)


@admin.register(SuperAdminProfile)
class SuperAdminProfileAdmin(admin.ModelAdmin):

    list_display = (
        'user',
        'phone',
        'created_at',
        'updated_at',
    )

    search_fields = (
        'user__username',
        'user__email',
        'phone',
    )


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):

    list_display = (
        'course_code',
        'name',
        'department',
        'is_active',
        'created_at',
    )

    list_filter = (
        'department',
        'is_active',
    )

    search_fields = (
        'course_code',
        'name',
        'department',
        'description',
    )

    filter_horizontal = ('lecturers',)

    list_editable = ('is_active',)


admin.site.site_header = "StarLight CompuTech Administrator"
admin.site.site_title = "StarLight CompuTech Administrator"
admin.site.index_title = "Welcome to StarLight CompuTech"

