
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

from .forms import (
    StudentPasswordResetForm,
    SuperAdminPasswordResetForm,
    AdministratorPasswordResetForm,
    StaffPasswordResetForm,
)

urlpatterns = [

    # Student authentication
    path('register/', views.register_student, name='register_student'),
    path('login/', views.student_login, name='student_login'),
    path('dashboard/', views.student_dashboard, name='student_dashboard'),
    path('logout/', views.student_logout, name='student_logout'),
    
    # Ordinary Administrator signup
    path(    
    'administrator/signup/',
    views.administrator_signup,
    name='administrator_signup'
    ),
    
    # Ordinary Administrator authentication
    path(
        'administrator/login/',
        views.administrator_login,
        name='administrator_login'
    ),
    
    path(
        'staff/login/',
        views.staff_login,
        name='staff_login'
    ),
    
    
    path(
        'lecturer/login/',
        views.lecturer_login,
        name='lecturer_login'
    ),
    
    path(
        'staff/logout/',
        views.staff_logout,
        name='staff_logout'
    ),
    
    path(
        'staff/profile-settings/',
        views.staff_profile_settings,
        name='staff_profile_settings'
    ),
    
    path(
        'staff/change-password/',
        views.staff_change_password,
        name='staff_change_password'
    ),
    
    path(
        'staff/dashboard/',
        views.staff_dashboard,
        name='staff_dashboard'
    ),
    
    # ==========================================
    # LECTURER MANAGEMENT ROUTES
    # ==========================================

    path(
        'lecturer/register/',
        views.process_lecturer_registration,
        name='lecturer_registration'
    ),
    
    path(
        'lecturer/dashboard/',
        views.lecturer_dashboard,
        name='lecturer_dashboard'
    ),
    
    path(
        'administrator/dashboard/',
        views.administrator_dashboard,
        name='administrator_dashboard'
    ),
    
    path(
        'administrator/logout/',
        views.administrator_logout,
        name='administrator_logout'
    ),
    
    
path(
    'administrator/password-change/',
    views.administrator_password_change,
    name='administrator_password_change'
),

path(
    'administrator/password-change/done/',
    views.administrator_password_change_done,
    name='administrator_password_change_done'
),

    
    # ==========================================
    # STAFF REGISTRATION
    # ==========================================

    # Super Administrator registers staff
    path(
        'superadmin/staff/register/',
        views.superadmin_staff_registration,
        name='superadmin_staff_registration'
    ),

    # Ordinary Administrator registers staff
    path(
        'administrator/staff/register/',
        views.administrator_staff_registration,
        name='administrator_staff_registration'
    ),
    
    
    # Ordinary Administrator manages registered staff
    path(
        'administrator/staff/',
        views.administrator_staff_management,
        name='administrator_staff_management'
    ),

    
    # ==========================================
    # SUPER ADMINISTRATOR STUDENT MANAGEMENT
    # ==========================================

    path(
        'superadmin/students/',
        views.student_management,
        name='student_management'
    ),

    path(
        'superadmin/student/<int:student_id>/approve/',
        views.approve_student,
        name='approve_student'
    ),

    path(
        'superadmin/student/<int:student_id>/reject/',
        views.reject_student,
        name='reject_student'
    ),

    path(
        'superadmin/student/<int:student_id>/deactivate/',
        views.deactivate_student,
        name='deactivate_student'
    ),

    path(
        'superadmin/student/<int:student_id>/reactivate/',
        views.reactivate_student,
        name='reactivate_student'
    ),

    path(
        'superadmin/student/<int:student_id>/delete/',
        views.delete_student,
        name='delete_student'
    ),

    # ==========================================
    # SUPER ADMINISTRATOR STAFF MANAGEMENT
    # ==========================================

    path(
        'superadmin/staff/',
        views.staff_management,
        name='staff_management'
    ),
    
    
    # ==========================================
    # LECTURER MANAGEMENT ROUTES
    # ==========================================

    path(
        'superadmin/lecturers/',
        views.lecturer_management,
        name='lecturer_management'
    ),

    path(
        'administrator/lecturers/',
        views.administrator_lecturer_management,
        name='administrator_lecturer_management'
    ),


    path(
        'superadmin/staff/<int:staff_id>/approve/',
        views.approve_staff,
        name='approve_staff'
    ),

    path(
        'superadmin/staff/<int:staff_id>/reject/',
        views.reject_staff,
        name='reject_staff'
    ),

    path(
        'superadmin/staff/<int:staff_id>/deactivate/',
        views.deactivate_staff,
        name='deactivate_staff'
    ),

    path(
        'superadmin/staff/<int:staff_id>/reactivate/',
        views.reactivate_staff,
        name='reactivate_staff'
    ),

    path(
        'superadmin/staff/<int:staff_id>/delete/',
        views.delete_staff,
        name='delete_staff'
    ),
    
    
    # ==========================================
    # SUPER ADMINISTRATOR LECTURER ACTIONS
    # ==========================================

    path(
        'superadmin/lecturers/<int:lecturer_id>/approve/',
        views.approve_lecturer,
        name='approve_lecturer'
    ),

    path(
        'superadmin/lecturers/<int:lecturer_id>/reject/',
        views.reject_lecturer,
        name='reject_lecturer'
    ),

    path(
        'superadmin/lecturers/<int:lecturer_id>/deactivate/',
        views.deactivate_lecturer,
        name='deactivate_lecturer'
    ),

    path(
        'superadmin/lecturers/<int:lecturer_id>/reactivate/',
        views.reactivate_lecturer,
        name='reactivate_lecturer'
    ),

    path(
        'superadmin/lecturers/<int:lecturer_id>/delete/',
        views.delete_lecturer,
        name='delete_lecturer'
    ),

    

    # ==========================================
    # ORDINARY ADMINISTRATOR PASSWORD RESET
    # ==========================================

    path(
        'administrator/password-reset/',
        auth_views.PasswordResetView.as_view(
            form_class=AdministratorPasswordResetForm,
            template_name='core/administrator_password_reset.html',
            email_template_name='core/administrator_password_reset_email.html',
            success_url='/administrator/password-reset/done/'
        ),
        name='administrator_password_reset'
    ),

    path(
        'administrator/password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='core/administrator_password_reset_done.html'
        ),
        name='administrator_password_reset_done'
    ),

    path(
        'administrator/reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='core/administrator_password_reset_confirm.html',
            success_url='/administrator/reset/done/'
        ),
        name='administrator_password_reset_confirm'
    ),

    path(
        'administrator/reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='core/administrator_password_reset_complete.html'
        ),
        name='administrator_password_reset_complete'
    ),
    
    
    # Student password reset
    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(
            form_class=StudentPasswordResetForm,
            template_name='core/password_reset.html',
            email_template_name='core/password_reset_email.html',
            success_url='/password-reset/done/'
        ),
        name='password_reset'
    ),

    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='core/password_reset_done.html'
        ),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='core/password_reset_confirm.html',
            success_url='/reset/done/'
        ),
        name='password_reset_confirm'
    ),

    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='core/password_reset_complete.html'
        ),
        name='password_reset_complete'
    ),
    
    
    # ==========================================
    # STAFF PASSWORD RESET
    # ==========================================
    
    path(
        'staff/password-reset/',
        auth_views.PasswordResetView.as_view(
            form_class=StaffPasswordResetForm,
            template_name='core/staff_password_reset.html',
            email_template_name='core/staff_password_reset_email.html',
            success_url='/staff/password-reset/done/'
        ),
        name='staff_password_reset'
    ),
    
    path(
        'staff/password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='core/staff_password_reset_done.html'
        ),
        name='staff_password_reset_done'
    ),
    
    path(
        'staff/reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='core/staff_password_reset_confirm.html',
            success_url='/staff/reset/done/'
        ),
        name='staff_password_reset_confirm'
    ),
    
    path(
        'staff/reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='core/staff_password_reset_complete.html'
        ),
        name='staff_password_reset_complete'
    ),
    
    
    # Super Administrator authentication
    path(
        'superadmin/login/',
        views.superadmin_login,
        name='superadmin_login'
    ),

    path(
        'superadmin/dashboard/',
        views.superadmin_dashboard,
        name='superadmin_dashboard'
    ),

    path(
        'superadmin/profile-settings/',
        views.superadmin_profile_settings,
        name='superadmin_profile_settings'
    ),

    # Super Administrator password change
    path(
        'superadmin/password-change/',
        views.superadmin_password_change,
        name='superadmin_password_change'
    ),

    path(
        'superadmin/password-change/done/',
        views.superadmin_password_change_done,
        name='superadmin_password_change_done'
    ),

    # Super Administrator password reset
    path(
        'superadmin/password-reset/',
        auth_views.PasswordResetView.as_view(
            form_class=SuperAdminPasswordResetForm,
            template_name='core/password_reset.html',
            email_template_name='core/superadmin_password_reset_email.html',
            success_url='/superadmin/password-reset/done/'
        ),
        name='superadmin_password_reset'
    ),

    path(
    'superadmin/password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(
            template_name='core/superadmin_password_reset_done.html'
        ),
        name='superadmin_password_reset_done'
    ),
    path(
        'superadmin/reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(
            template_name='core/password_reset_confirm.html',
            success_url='/superadmin/reset/done/'
        ),
        name='superadmin_password_reset_confirm'
    ),

    path(
        'superadmin/reset/done/',
        auth_views.PasswordResetCompleteView.as_view(
            template_name='core/superadmin_password_reset_complete.html'
        ),
        name='superadmin_password_reset_complete'
    ),

    path(
        'superadmin/logout/',
        views.superadmin_logout,
        name='superadmin_logout'
    ),
    
    # Administrator Approval
    path(
        'superadmin/administrator/<int:administrator_id>/approve/',
        views.approve_administrator,
        name='approve_administrator'
    ),

    path(
        'superadmin/administrator/<int:administrator_id>/reject/',
        views.reject_administrator,
        name='reject_administrator'
    ),
    
        
    # ==========================================
    # SUPER ADMINISTRATOR MANAGEMENT
    # ==========================================
    
    path(
        'superadmin/administrators/',
        views.administrator_management,
        name='administrator_management'
    ),
    
    path(
        'superadmin/administrator/<int:administrator_id>/deactivate/',
        views.deactivate_administrator,
        name='deactivate_administrator'
    ),
    
    path(
        'superadmin/administrator/<int:administrator_id>/reactivate/',
        views.reactivate_administrator,
        name='reactivate_administrator'
    ),
    
    path(
        'superadmin/administrator/<int:administrator_id>/delete/',
        views.delete_administrator,
        name='delete_administrator'
    ),
    
    
    # ==========================================
    # SUPER ADMINISTRATOR COURSE MANAGEMENT
    # ==========================================

    path(
        'superadmin/courses/',
        views.course_management,
        name='course_management'
    ),

    path(
        'superadmin/courses/add/',
        views.add_course,
        name='add_course'
    ),

    path(
        'superadmin/courses/<int:course_id>/edit/',
        views.edit_course,
        name='edit_course'
    ),

    path(
        'superadmin/courses/<int:course_id>/delete/',
        views.delete_course,
        name='delete_course'
    ),
    
    path(
        'superadmin/courses/<int:course_id>/toggle-status/',
        views.toggle_course_status,
        name='toggle_course_status'
    ),
    
    
    path(
        'superadmin/courses/<int:course_id>/details/',
        views.course_details,
        name='course_details'
    ),
    
    path(
        'superadmin/courses/<int:course_id>/learning-materials/',
        views.course_learning_materials,
        name='course_learning_materials'
    ),
        
    
    path(
        'superadmin/courses/<int:course_id>/enrollment/',
        views.course_enrollment,
        name='course_enrollment'
    ),
    
    path(
        'superadmin/courses/<int:course_id>/assigned-lecturers/',
        views.course_assigned_lecturers,
        name='course_assigned_lecturers'
    ),
    
        # ==========================================
    # SUPER ADMINISTRATOR LEARNING TOPICS
    # ==========================================

    path(
        'superadmin/courses/<int:course_id>/topics/',
        views.course_learning_topics,
        name='course_learning_topics'
    ),

    path(
        'superadmin/courses/<int:course_id>/topics/add/',
        views.add_learning_topic,
        name='add_learning_topic'
    ),

    path(
        'superadmin/topics/<int:topic_id>/edit/',
        views.edit_learning_topic,
        name='edit_learning_topic'
    ),

    path(
        'superadmin/topics/<int:topic_id>/delete/',
        views.delete_learning_topic,
        name='delete_learning_topic'
    ),



    
    # ==========================================
    # SUPER ADMINISTRATOR COURSE MATERIALS
    # ==========================================
    
    path(
        'superadmin/course-materials/',
        views.course_material_management,
        name='course_material_management'
    ),
    
    path(
        'superadmin/course-materials/upload/',
        views.upload_course_material,
        name='upload_course_material'
    ),


        
]
