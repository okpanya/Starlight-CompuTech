
from django.contrib import admin

from .models import (
    StudentProfile,
    SuperAdminProfile,
    Course,
    CourseMaterial,
    LearningTopic,
    PracticalExercise,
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


# ==========================================
# COURSE MATERIAL ADMIN
# ==========================================

@admin.register(CourseMaterial)
class CourseMaterialAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'course',
        'topic',
        'uploaded_by',
        'is_active',
        'uploaded_at',
    )

    list_filter = (
        'course',
        'topic',
        'is_active',
    )

    search_fields = (
        'title',
        'description',
        'course__name',
        'topic__title',
    )

    list_editable = ('is_active',)


# ==========================================
# LEARNING TOPIC ADMIN
# ==========================================

@admin.register(LearningTopic)
class LearningTopicAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'course',
        'order',
        'is_active',
        'created_at',
    )

    list_filter = (
        'course',
        'is_active',
    )

    search_fields = (
        'title',
        'description',
        'course__name',
        'course__course_code',
    )

    list_editable = (
        'order',
        'is_active',
    )


# ==========================================
# PRACTICAL EXERCISE ADMIN
# ==========================================

@admin.register(PracticalExercise)
class PracticalExerciseAdmin(admin.ModelAdmin):

    list_display = (
        'title',
        'topic',
        'language',
        'order',
        'is_active',
        'created_at',
    )

    list_filter = (
        'language',
        'is_active',
        'topic__course',
    )

    search_fields = (
        'title',
        'instructions',
        'topic__title',
        'topic__course__name',
    )

    list_editable = (
        'order',
        'is_active',
    )

    list_select_related = (
        'topic',
        'topic__course',
    )


