
import logging
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import HttpResponseForbidden
from django.contrib.auth.models import User
from django.contrib.auth import (
    authenticate,
    login,
    logout,
    update_session_auth_hash,
)
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.views import PasswordChangeView, PasswordChangeDoneView
from django.views.decorators.http import require_POST
from django import forms
from django.db.models import Q
from django.db import transaction

from .forms import (
    StudentRegistrationForm,
    AdministratorSignupForm,
    StaffRegistrationForm,
    LecturerRegistrationForm,
    StaffAccountUpdateForm,
    StaffProfileUpdateForm,
    StaffPasswordChangeForm,
    CourseForm,
    CourseMaterialForm,
    LearningTopicForm,
    PracticalExerciseForm,
)

from .models import (
    StudentProfile,
    SuperAdminProfile,
    AdministratorProfile,
    StaffProfile,
    LecturerProfile,
    Course,
    CourseMaterial,
    LearningTopic,
    PracticalExercise,
)
logger = logging.getLogger(__name__)

# ==========================================
# HOME PAGE
# ==========================================

def home(request):
    return render(request, 'core/home.html')


# ==========================================
# STUDENT REGISTRATION
# ==========================================

def register_student(request):

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)

        if form.is_valid():

            try:
                with transaction.atomic():

                    user = form.save()

                    StudentProfile.objects.create(
                        user=user,
                        phone=form.cleaned_data['phone'],
                        gender=form.cleaned_data['gender'],
                        course=form.cleaned_data['course']
                        
                    )

            except Exception:
                logger.exception(
                    "Unexpected error during student registration."
                )

                form.add_error(
                    None,
                    "Registration could not be completed. "
                    "Please try again later."
                )

            else:
                return render(
                    request,
                    'core/registration_success.html'
                )

    else:
        form = StudentRegistrationForm()

    return render(
        request,
        'core/register.html',
        {'form': form}
    )


# ==========================================
# STUDENT LOGIN
# ==========================================


# ==========================================
# STUDENT LOGIN
# ==========================================

def student_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None:

                try:
                    profile = user.studentprofile

                except StudentProfile.DoesNotExist:
                    return render(
                        request,
                        'core/login.html',
                        {'error': 'Student profile not found.'}
                    )

                if profile.approval_status == 'approved':
                    login(request, user)
                    return redirect('student_dashboard')

                elif profile.approval_status == 'pending':
                    return render(
                        request,
                        'core/login.html',
                        {
                            'error': (
                                'Your account is awaiting '
                                'administrator approval.'
                            )
                        }
                    )

                else:
                    return render(
                        request,
                        'core/login.html',
                        {
                            'error': (
                                'Your registration has been rejected. '
                                'Please contact the administrator.'
                            )
                        }
                    )

        except Exception:
            logger.exception(
                "Unexpected error during student login."
            )

            return render(
                request,
                'core/login.html',
                {
                    'error': (
                        'Unable to complete your login. '
                        'Please try again later.'
                    )
                }
            )

        return render(
            request,
            'core/login.html',
            {'error': 'Invalid username or password.'}
        )

    return render(request, 'core/login.html')


# ==========================================
# STUDENT DASHBOARD
# ==========================================

@login_required
def student_dashboard(request):

    # Prevent non-students from accessing the student dashboard
    if not StudentProfile.objects.filter(user=request.user).exists():
        return redirect('superadmin_dashboard') if request.user.is_superuser else redirect('student_login')

    profile = StudentProfile.objects.get(user=request.user)

    course = Course.objects.filter(
        name__iexact=profile.course
    ).first()

    materials = CourseMaterial.objects.filter(
        course=course,
        is_active=True
    ).order_by('-uploaded_at') if course else CourseMaterial.objects.none()

    return render(
        request,
        'core/student_dashboard.html',
        {
            'profile': profile,
            'course': course,
            'materials': materials,
        }
    )    

# ==========================================
# STUDENT LOGOUT
# ==========================================

def student_logout(request):

    logout(request)
    return redirect('student_login')

# ==========================================
# ORDINARY ADMINISTRATOR SIGNUP
# ==========================================

#def administrator_signup(request):
#
#    if request.user.is_authenticated:
#        return redirect('home')
#
#    if request.method == 'POST':
#
#        form = AdministratorSignupForm(request.POST)
#
#        if form.is_valid():
#
#            form.save()
#
#            return render(
#                request,
#                'core/administrator_signup_success.html'
#            )
#
#    else:
#        form = AdministratorSignupForm()
#
#    return render(
#        request,
#        'core/administrator_signup.html',
#        {'form': form}
#    )





# ==========================================
# ADMINISTRATOR REGISTRATION
# ==========================================

def administrator_signup(request):

    if request.method == 'POST':

        form = AdministratorSignupForm(request.POST)

        if form.is_valid():

            try:
                with transaction.atomic():

                    form.save()

            except Exception:
                logger.exception(
                    "Unexpected error during administrator registration."
                )

                form.add_error(
                    None,
                    "Your application could not be submitted. "
                    "Please try again later."
                )

            else:
                return render(
                    request,
                    'core/administrator_signup_success.html'
                )

    else:
        form = AdministratorSignupForm()

    return render(
        request,
        'core/administrator_signup.html',
        {'form': form}
    )

# ==========================================
# SUPER ADMINISTRATOR LOGIN
# ==========================================

def superadmin_login(request):

    # Redirect an already authenticated Super Administrator.
    if request.user.is_authenticated and request.user.is_superuser:
        return redirect('superadmin_dashboard')

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = authenticate(
                request,
                username=username,
                password=password
            )

            if (
                user is not None
                and user.is_active
                and user.is_superuser
            ):

                login(request, user)

                return redirect('superadmin_dashboard')

        except Exception:
            logger.exception(
                "Unexpected error during Super Administrator login."
            )

            return render(
                request,
                'core/superadmin_login.html',
                {
                    'error': (
                        'Unable to complete your login. '
                        'Please try again later.'
                    )
                }
            )

        return render(
            request,
            'core/superadmin_login.html',
            {
                'error': (
                    'Invalid username or password, '
                    'or unauthorized access.'
                )
            }
        )

    return render(
        request,
        'core/superadmin_login.html'
    )


# ==========================================
# SUPER ADMINISTRATOR ACCESS CHECK
# ==========================================

def is_superadmin(user):

    return user.is_authenticated and user.is_active and user.is_superuser


def is_approved_administrator(user):

    return (
        user.is_authenticated
        and user.is_active
        and hasattr(user, 'administrator_profile')
        and user.administrator_profile.approval_status == 'approved'
    )
    
# ==========================================
# STAFF REGISTRATION PROCESS
# ==========================================




# ==========================================
# PROCESS STAFF REGISTRATION
# ==========================================

def process_staff_registration(request, registered_by=None):

    # ==========================================
    # VERIFY AUTHENTICATION
    # ==========================================

    if not request.user.is_authenticated:
        return HttpResponseForbidden(
            'You must log in to register staff.'
        )

    # ==========================================
    # VERIFY REGISTRATION PERMISSIONS
    # ==========================================

    if request.user.is_superuser:

        pass

    else:

        administrator_profile = getattr(
            request.user,
            'administrator_profile',
            None
        )

        if (
            administrator_profile is None
            or administrator_profile.approval_status != 'approved'
        ):
            return HttpResponseForbidden(
                'You are not authorized to register staff.'
            )

    # Always record the actual logged-in user.
    registered_by = request.user

    # ==========================================
    # PROCESS STAFF REGISTRATION
    # ==========================================

    if request.method == 'POST':

        form = StaffRegistrationForm(request.POST)

        if form.is_valid():

            try:
                with transaction.atomic():

                    staff_user = form.save(
                        registered_by=registered_by
                    )

            except Exception:
                logger.exception(
                    "Unexpected error during staff registration."
                )

                form.add_error(
                    None,
                    "Staff registration could not be completed. "
                    "Please try again later."
                )

            else:

                messages.success(
                    request,
                    f'Staff account for {staff_user.username} '
                    'has been registered successfully and is '
                    'awaiting Super Administrator approval.'
                )

                if request.user.is_superuser:
                    return redirect('staff_management')

                return redirect('administrator_dashboard')

    else:
        form = StaffRegistrationForm()

    return render(
        request,
        'core/staff_registration.html',
        {
            'form': form
        }
    )
    
    

# ==========================================
# PROCESS LECTURER REGISTRATION
# ==========================================

def process_lecturer_registration(request, registered_by=None):

    # ==========================================
    # VERIFY AUTHENTICATION
    # ==========================================

    if not request.user.is_authenticated:
        return HttpResponseForbidden(
            'You must log in to register lecturers.'
        )

    # ==========================================
    # VERIFY REGISTRATION PERMISSIONS
    # ==========================================

    if request.user.is_superuser:

        pass

    else:

        administrator_profile = getattr(
            request.user,
            'administrator_profile',
            None
        )

        if (
            administrator_profile is None
            or administrator_profile.approval_status != 'approved'
        ):
            return HttpResponseForbidden(
                'You are not authorized to register lecturers.'
            )

    # Always record the actual logged-in user.
    registered_by = request.user

    # ==========================================
    # PROCESS LECTURER REGISTRATION
    # ==========================================

    if request.method == 'POST':

        form = LecturerRegistrationForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            try:
                with transaction.atomic():

                    lecturer_user = form.save(
                        registered_by=registered_by
                    )

            except Exception:
                logger.exception(
                    "Unexpected error during lecturer registration."
                )

                form.add_error(
                    None,
                    "Lecturer registration could not be completed. "
                    "Please try again later."
                )

            else:

                messages.success(
                    request,
                    f'Lecturer account for {lecturer_user.username} '
                    'has been registered successfully and is '
                    'awaiting Super Administrator approval.'
                )

                if request.user.is_superuser:
                    return redirect('lecturer_management')

                return redirect('administrator_dashboard')

    else:
        form = LecturerRegistrationForm()

    return render(
        request,
        'core/lecturer_registration.html',
        {
            'form': form
        }
    )

    


# ==========================================
# SUPER ADMINISTRATOR REGISTERS STAFF
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def superadmin_staff_registration(request):

    return process_staff_registration(
        request,
        registered_by=request.user
    )

# ==========================================
# APPROVED ADMINISTRATOR REGISTERS STAFF
# ==========================================

@login_required(login_url='administrator_login')
@user_passes_test(
    is_approved_administrator,
    login_url='administrator_login'
)
def administrator_staff_registration(request):

    return process_staff_registration(
        request,
        registered_by=request.user
    )



# ==========================================
# SUPER ADMINISTRATOR DASHBOARD
# ==========================================


@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def superadmin_dashboard(request):

    profile, created = SuperAdminProfile.objects.get_or_create(
        user=request.user
    )

    administrators = AdministratorProfile.objects.select_related(
        'user'
    ).order_by('-created_at')

    pending_administrators = administrators.filter(
        approval_status='pending'
    )

    # Student statistics
    total_students = StudentProfile.objects.count()
    pending_students = StudentProfile.objects.filter(
        approval_status='pending'
    ).count()
    approved_students = StudentProfile.objects.filter(
        approval_status='approved'
    ).count()

    # Administrator statistics
    total_administrators = administrators.count()
    pending_count = pending_administrators.count()
    approved_administrators = administrators.filter(
        approval_status='approved'
    ).count()

    # Overall user statistics
    total_users = User.objects.count()
    active_users = User.objects.filter(is_active=True).count()
    inactive_users = User.objects.filter(is_active=False).count()
    
    # Course statistics
    total_courses = Course.objects.count()

    active_courses = Course.objects.filter(
        is_active=True
    ).count()

    inactive_courses = Course.objects.filter(
        is_active=False
    ).count()

    
    return render(
        request,
        'core/superadmin_dashboard.html',
        {
            'admin_user': request.user,
            'profile': profile,
            'administrators': administrators,
            'pending_administrators': pending_administrators,
    
            'total_students': total_students,
            'pending_students': pending_students,
            'approved_students': approved_students,
    
            'total_administrators': total_administrators,
            'pending_count': pending_count,
            'approved_administrators': approved_administrators,
    
            'total_users': total_users,
            'active_users': active_users,
            'inactive_users': inactive_users,
    
            'total_courses': total_courses,
            'active_courses': active_courses,
            'inactive_courses': inactive_courses,
        }
    )

# ==========================================
# SUPER ADMINISTRATOR PROFILE SETTINGS
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def superadmin_profile_settings(request):

    profile, created = SuperAdminProfile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':

        user = request.user

        user.first_name = request.POST.get('first_name', '').strip()
        user.last_name = request.POST.get('last_name', '').strip()
        user.email = request.POST.get('email', '').strip()

        user.save()

        profile.phone = request.POST.get('phone', '').strip()

        # Remove existing profile photograph
        if request.POST.get('remove_profile_image') == 'yes':

            if profile.profile_image:
                profile.profile_image.delete(save=False)

            profile.profile_image = None

        # Upload or replace profile photograph
        uploaded_image = request.FILES.get('profile_image')

        if uploaded_image:

            image_field = forms.ImageField()

            try:
                image_field.clean(uploaded_image)

                if uploaded_image.size > 5 * 1024 * 1024:
                    raise forms.ValidationError(
                        'Image must not exceed 5MB.'
                    )

                # Delete previous photograph after successful validation
                if profile.profile_image:
                    profile.profile_image.delete(save=False)

                profile.profile_image = uploaded_image

            except forms.ValidationError as error:

                messages.error(request, str(error))

                return redirect('superadmin_profile_settings')

        profile.save()

        messages.success(
            request,
            'Your administrator profile has been updated successfully.'
        )

        return redirect('superadmin_profile_settings')

    return render(
        request,
        'core/superadmin_profile_settings.html',
        {
            'admin_user': request.user,
            'profile': profile
        }
    )


# ==========================================
# SUPER ADMINISTRATOR LOGOUT
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def superadmin_logout(request):

    logout(request)

    return redirect('superadmin_login')


# ==========================================
# SUPER ADMINISTRATOR PASSWORD CHANGE
# ==========================================


# ==========================================
# SUPER ADMINISTRATOR PASSWORD CHANGE
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def superadmin_password_change(request):

    try:
        return PasswordChangeView.as_view(
            template_name='core/superadmin_password_change.html',
            success_url='/superadmin/password-change/done/'
        )(request)

    except Exception:
        logger.exception(
            "Unexpected error during Super Administrator password change."
        )

        messages.error(
            request,
            'Unable to change your password. Please try again later.'
        )

        return redirect('superadmin_dashboard')


# ==========================================
# SUPER ADMINISTRATOR PASSWORD CHANGE DONE
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def superadmin_password_change_done(request):

    try:
        return PasswordChangeDoneView.as_view(
            template_name='core/superadmin_password_change_done.html'
        )(request)

    except Exception:
        logger.exception(
            "Unexpected error displaying Super Administrator "
            "password change confirmation."
        )

        messages.error(
            request,
            'Your password confirmation page could not be displayed.'
        )

        return redirect('superadmin_dashboard')


# ==========================================
# ADMINISTRATOR LOGIN
# ==========================================

def administrator_login(request):

    # ==========================================
    # PROCESS ADMINISTRATOR LOGIN
    # ==========================================

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = authenticate(
                request,
                username=username,
                password=password
            )

            if user is not None and user.is_active and not user.is_superuser:

                try:
                    profile = user.administrator_profile

                except AdministratorProfile.DoesNotExist:

                    return render(
                        request,
                        'core/administrator_login.html',
                        {
                            'error': (
                                'This account is not registered '
                                'as an Administrator.'
                            )
                        }
                    )

                if profile.approval_status == 'approved':

                    login(request, user)

                    return redirect('administrator_dashboard')

                elif profile.approval_status == 'pending':

                    return render(
                        request,
                        'core/administrator_login.html',
                        {
                            'error': (
                                'Your account is awaiting '
                                'Super Administrator approval.'
                            )
                        }
                    )

                else:

                    return render(
                        request,
                        'core/administrator_login.html',
                        {
                            'error': (
                                'Your Administrator account has '
                                'been rejected. Please contact '
                                'the Super Administrator.'
                            )
                        }
                    )

        except Exception:
            logger.exception(
                "Unexpected error during administrator login."
            )

            return render(
                request,
                'core/administrator_login.html',
                {
                    'error': (
                        'Unable to complete your login. '
                        'Please try again later.'
                    )
                }
            )

        return render(
            request,
            'core/administrator_login.html',
            {
                'error': (
                    'Invalid username or password, '
                    'or unauthorized access.'
                )
            }
        )

    return render(
        request,
        'core/administrator_login.html'
    )
    
    
# ==========================================
# STAFF LOGIN
# ==========================================

def staff_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            staff_profile = getattr(
                user,
                'staff_profile',
                None
            )

            if staff_profile is None:
                messages.error(
                    request,
                    'You are not registered as a staff member.'
                )

            elif staff_profile.approval_status != 'approved':
                messages.error(
                    request,
                    'Your staff account has not been approved.'
                )

            elif not user.is_active:
                messages.error(
                    request,
                    'Your account has been deactivated.'
                )

            else:
                login(request, user)
                return redirect('staff_dashboard')

        else:
            messages.error(
                request,
                'Invalid login credentials.'
            )

    return render(
        request,
        'core/staff_login.html'
    )
    
    
# ==========================================
# LECTURER LOGIN
# ==========================================

def lecturer_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            lecturer_profile = getattr(
                user,
                'lecturer_profile',
                None
            )

            if lecturer_profile is None:
                messages.error(
                    request,
                    'You are not registered as a lecturer.'
                )

            elif lecturer_profile.approval_status != 'approved':
                messages.error(
                    request,
                    'Your lecturer account has not been approved.'
                )

            elif not user.is_active:
                messages.error(
                    request,
                    'Your account has been deactivated.'
                )

            else:
                login(request, user)
                return redirect('lecturer_dashboard')

        else:
            messages.error(
                request,
                'Invalid login credentials.'
            )

    return render(
        request,
        'core/lecturer_login.html'
    )



# ==========================================
# STAFF DASHBOARD
# ==========================================

@login_required(login_url='staff_login')
def staff_dashboard(request):

    staff_profile = getattr(
        request.user,
        'staff_profile',
        None
    )

    if (
        staff_profile is None
        or staff_profile.approval_status != 'approved'
        or not request.user.is_active
    ):
        return HttpResponseForbidden(
            'You are not authorized to access the Staff Dashboard.'
        )

    return render(
        request,
        'core/staff_dashboard.html',
        {
            'staff_profile': staff_profile
        }
    )
    
# ==========================================
# LECTURER DASHBOARD
# ==========================================

@login_required(login_url='lecturer_login')
def lecturer_dashboard(request):

    lecturer_profile = getattr(
        request.user,
        'lecturer_profile',
        None
    )

    if (
        lecturer_profile is None
        or lecturer_profile.approval_status != 'approved'
        or not request.user.is_active
    ):
        return HttpResponseForbidden(
            'You are not authorized to access the Lecturer Dashboard.'
        )

    return render(
        request,
        'core/lecturer_dashboard.html',
        {
            'lecturer_profile': lecturer_profile
        }
    )

# ==========================================
# STAFF LOGOUT
# ==========================================

@login_required(login_url='staff_login')
def staff_logout(request):

    logout(request)

    messages.success(
        request,
        'You have successfully logged out.'
    )

    return redirect('staff_login')


# ==========================================
# STAFF PROFILE SETTINGS
# ==========================================

@login_required(login_url='staff_login')
def staff_profile_settings(request):

    staff_profile = getattr(
        request.user,
        'staff_profile',
        None
    )

    if (
        staff_profile is None
        or staff_profile.approval_status != 'approved'
        or not request.user.is_active
    ):
        return HttpResponseForbidden(
            'You are not authorized to access Staff Profile Settings.'
        )

    if request.method == 'POST':

        account_form = StaffAccountUpdateForm(
            request.POST,
            instance=request.user
        )

        profile_form = StaffProfileUpdateForm(
            request.POST,
            request.FILES,
            instance=staff_profile
        )

        if account_form.is_valid() and profile_form.is_valid():

            account_form.save()
            profile_form.save()

            messages.success(
                request,
                'Your profile has been updated successfully.'
            )

            return redirect('staff_profile_settings')

        else:

            messages.error(
                request,
                'Please correct the errors below.'
            )

    else:

        account_form = StaffAccountUpdateForm(
            instance=request.user
        )

        profile_form = StaffProfileUpdateForm(
            instance=staff_profile
        )

    return render(
        request,
        'core/staff_profile_settings.html',
        {
            'account_form': account_form,
            'profile_form': profile_form,
            'staff_profile': staff_profile
        }
    )
    
    
# ==========================================
# STAFF PASSWORD CHANGE
# ==========================================

@login_required(login_url='staff_login')
def staff_change_password(request):

    staff_profile = getattr(
        request.user,
        'staff_profile',
        None
    )

    if (
        staff_profile is None
        or staff_profile.approval_status != 'approved'
        or not request.user.is_active
    ):
        return HttpResponseForbidden(
            'You are not authorized to change your password.'
        )

    if request.method == 'POST':

        form = StaffPasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(
                request,
                user
            )

            messages.success(
                request,
                'Your password has been changed successfully.'
            )

            return redirect('staff_change_password')

        else:

            messages.error(
                request,
                'Please correct the errors below.'
            )

    else:

        form = StaffPasswordChangeForm(
            request.user
        )

    return render(
        request,
        'core/staff_change_password.html',
        {
            'form': form
        }
    )





# ==========================================
# ORDINARY ADMINISTRATOR ACCESS CHECK
# ==========================================

def is_ordinary_administrator(user):

    if not user.is_authenticated or not user.is_active:
        return False

    if user.is_superuser:
        return False

    try:
        profile = user.administrator_profile

        return profile.approval_status == 'approved'

    except AdministratorProfile.DoesNotExist:

        return False


# ==========================================
# ORDINARY ADMINISTRATOR DASHBOARD
# ==========================================

@login_required(login_url='administrator_login')
@user_passes_test(
    is_ordinary_administrator,
    login_url='administrator_login'
)
def administrator_dashboard(request):

    profile = AdministratorProfile.objects.get(
        user=request.user
    )

    return render(
        request,
        'core/administrator_dashboard.html',
        {
            'admin_user': request.user,
            'profile': profile
        }
    )
    
    

# ==========================================
# ADMINISTRATOR PASSWORD CHANGE
# ==========================================

@login_required(login_url='administrator_login')
@user_passes_test(
    is_ordinary_administrator,
    login_url='administrator_login'
)
def administrator_password_change(request):

    try:
        return PasswordChangeView.as_view(
            template_name='core/administrator_password_change.html',
            success_url='/administrator/password-change/done/'
        )(request)

    except Exception:
        logger.exception(
            "Unexpected error during Administrator password change."
        )

        messages.error(
            request,
            'Unable to change your password. Please try again later.'
        )

        return redirect('administrator_dashboard')


# ==========================================
# ADMINISTRATOR PASSWORD CHANGE DONE
# ==========================================

@login_required(login_url='administrator_login')
@user_passes_test(
    is_ordinary_administrator,
    login_url='administrator_login'
)
def administrator_password_change_done(request):

    try:
        return PasswordChangeDoneView.as_view(
            template_name='core/administrator_password_change_done.html'
        )(request)

    except Exception:
        logger.exception(
            "Unexpected error displaying Administrator "
            "password change confirmation."
        )

        messages.error(
            request,
            'Your password confirmation page could not be displayed.'
        )

        return redirect('administrator_dashboard')



# ==========================================
# ORDINARY ADMINISTRATOR LOGOUT
# ==========================================

@login_required(login_url='administrator_login')
@user_passes_test(
    is_ordinary_administrator,
    login_url='administrator_login'
)
def administrator_logout(request):

    logout(request)

    return redirect('administrator_login')

# ==========================================
# SUPER ADMINISTRATOR APPROVES ADMINISTRATOR
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def approve_administrator(request, administrator_id):

    administrator = get_object_or_404(
        AdministratorProfile,
        id=administrator_id
    )

    # Approve Administrator
    administrator.approval_status = 'approved'
    administrator.save(update_fields=['approval_status'])

    # Activate Administrator account
    administrator.user.is_active = True
    administrator.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{administrator.user.username} has been approved successfully.'
    )

    return redirect('superadmin_dashboard')


# ==========================================
# SUPER ADMINISTRATOR REJECTS ADMINISTRATOR
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reject_administrator(request, administrator_id):

    administrator = get_object_or_404(
        AdministratorProfile,
        id=administrator_id
    )

    # Reject Administrator
    administrator.approval_status = 'rejected'
    administrator.save(update_fields=['approval_status'])

    # Deactivate Administrator account
    administrator.user.is_active = False
    administrator.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{administrator.user.username} has been rejected.'
    )

    return redirect('superadmin_dashboard')

# ==========================================
# SUPER ADMINISTRATOR STUDENT MANAGEMENT
# ==========================================

# VIEW ALL STUDENTS

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def student_management(request):

    students = StudentProfile.objects.select_related(
        'user'
    ).order_by('-registration_date')

    return render(
        request,
        'core/student_management.html',
        {
            'students': students
        }
    )
    
    
# ==========================================
# SUPER ADMINISTRATOR MANAGEMENT
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def administrator_management(request):

    administrators = AdministratorProfile.objects.select_related(
        'user'
    ).order_by('-created_at')

    # Search administrators
    search_query = request.GET.get('search', '')

    if search_query:
        administrators = administrators.filter(
            Q(user__username__icontains=search_query) |
            Q(user__first_name__icontains=search_query) |
            Q(user__last_name__icontains=search_query) |
            Q(user__email__icontains=search_query)
        )

    # Filter by approval status
    status_filter = request.GET.get('status', '')

    if status_filter:
        administrators = administrators.filter(
            approval_status=status_filter
        )

    return render(
        request,
        'core/administrator_management.html',
        {
            'administrators': administrators,
            'search_query': search_query,
            'status_filter': status_filter,
        }
    )
    
    
# ==========================================
# DEACTIVATE ADMINISTRATOR
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def deactivate_administrator(request, administrator_id):

    administrator = get_object_or_404(
        AdministratorProfile,
        id=administrator_id
    )

    administrator.user.is_active = False
    administrator.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{administrator.user.username} has been deactivated.'
    )

    return redirect('administrator_management')


# ==========================================
# REACTIVATE ADMINISTRATOR
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reactivate_administrator(request, administrator_id):

    administrator = get_object_or_404(
        AdministratorProfile,
        id=administrator_id
    )

    if administrator.approval_status != 'approved':
        messages.error(
            request,
            'Only approved administrators can be reactivated.'
        )
        return redirect('administrator_management')

    administrator.user.is_active = True
    administrator.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{administrator.user.username} has been reactivated.'
    )

    return redirect('administrator_management')


# ==========================================
# DELETE ADMINISTRATOR
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def delete_administrator(request, administrator_id):

    administrator = get_object_or_404(
        AdministratorProfile,
        id=administrator_id
    )

    username = administrator.user.username

    administrator.user.delete()

    messages.success(
        request,
        f'Administrator account {username} has been deleted successfully.'
    )

    return redirect('administrator_management')




# APPROVE STUDENT

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def approve_student(request, student_id):

    student = get_object_or_404(
        StudentProfile,
        id=student_id
    )

    student.approval_status = 'approved'
    student.save(update_fields=['approval_status'])

    student.user.is_active = True
    student.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{student.user.username} has been approved successfully.'
    )

    return redirect('student_management')


# REJECT STUDENT

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reject_student(request, student_id):

    student = get_object_or_404(
        StudentProfile,
        id=student_id
    )

    student.approval_status = 'rejected'
    student.save(update_fields=['approval_status'])

    student.user.is_active = False
    student.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{student.user.username} has been rejected.'
    )

    return redirect('student_management')


# DEACTIVATE STUDENT

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def deactivate_student(request, student_id):

    student = get_object_or_404(
        StudentProfile,
        id=student_id
    )

    if student.approval_status != 'approved':

        messages.error(
            request,
            'Only approved students can be deactivated.'
        )

        return redirect('student_management')

    student.user.is_active = False
    student.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{student.user.username} has been deactivated.'
    )

    return redirect('student_management')


# REACTIVATE STUDENT

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reactivate_student(request, student_id):

    student = get_object_or_404(
        StudentProfile,
        id=student_id
    )

    if student.approval_status != 'approved':

        messages.error(
            request,
            'Only approved students can be reactivated.'
        )

        return redirect('student_management')

    student.user.is_active = True
    student.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{student.user.username} has been reactivated.'
    )

    return redirect('student_management')


# PERMANENTLY DELETE STUDENT

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def delete_student(request, student_id):

    student = get_object_or_404(
        StudentProfile,
        id=student_id
    )

    username = student.user.username

    student.user.delete()

    messages.success(
        request,
        f'{username} has been permanently deleted.'
    )

    return redirect('student_management')

# ==========================================
# SUPER ADMINISTRATOR STAFF MANAGEMENT
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def staff_management(request):

    search_query = request.GET.get('q', '').strip()

    staff_members = StaffProfile.objects.select_related(
        'user',
        'registered_by'
    )

    if search_query:

        staff_members = staff_members.filter(
            Q(user__username__icontains=search_query)
            | Q(user__first_name__icontains=search_query)
            | Q(user__last_name__icontains=search_query)
            | Q(user__email__icontains=search_query)
            | Q(phone__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(position__icontains=search_query)
        )

    staff_members = staff_members.order_by('-registration_date')

    return render(
        request,
        'core/staff_management.html',
        {
            'staff_members': staff_members,
            'search_query': search_query
        }
    )
    

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def lecturer_management(request):

    search_query = request.GET.get('q', '').strip()

    lecturers = LecturerProfile.objects.select_related(
        'user',
        'registered_by'
    )

    if search_query:

        lecturers = lecturers.filter(
            Q(user__username__icontains=search_query)
            | Q(user__first_name__icontains=search_query)
            | Q(user__last_name__icontains=search_query)
            | Q(user__email__icontains=search_query)
            | Q(phone__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(qualification__icontains=search_query)
            | Q(specialization__icontains=search_query)
        )

    lecturers = lecturers.order_by('-registration_date')

    return render(
        request,
        'core/lecturer_management.html',
        {
            'lecturers': lecturers,
            'search_query': search_query
        }
    )


# ==========================================
# SUPER ADMINISTRATOR COURSE MANAGEMENT
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def course_management(request):

    search_query = request.GET.get('q', '').strip()

    courses = Course.objects.prefetch_related(
        'lecturers__user'
    )

    if search_query:

        courses = courses.filter(
            Q(name__icontains=search_query)
            | Q(course_code__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(lecturers__user__username__icontains=search_query)
            | Q(lecturers__user__first_name__icontains=search_query)
            | Q(lecturers__user__last_name__icontains=search_query)
        ).distinct()

    courses = courses.order_by('-created_at')

    return render(
        request,
        'core/course_management.html',
        {
            'courses': courses,
            'search_query': search_query
        }
    )



# ==========================================
# ADD COURSE
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def add_course(request):

    if request.method == 'POST':

        form = CourseForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Course created successfully.'
            )

            return redirect('course_management')

    else:

        form = CourseForm()

    return render(
        request,
        'core/add_course.html',
        {
            'form': form
        }
    )



# ==========================================
# EDIT COURSE
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def edit_course(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    if request.method == 'POST':

        form = CourseForm(
            request.POST,
            instance=course
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                'Course updated successfully.'
            )

            return redirect('course_management')

    else:

        form = CourseForm(instance=course)

    return render(
        request,
        'core/edit_course.html',
        {
            'form': form,
            'course': course
        }
    )
    


# ==========================================
# DELETE COURSE
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def delete_course(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    # Check whether the course has learning materials
    materials_count = CourseMaterial.objects.filter(
        course=course
    ).count()

    if materials_count > 0:

        messages.error(
            request,
            f'{course.name} cannot be deleted because '
            f'it has {materials_count} learning material(s). '
            'Deactivate the course instead.'
        )

        return redirect('course_management')

    course_name = course.name

    course.delete()

    messages.success(
        request,
        f'{course_name} was deleted successfully.'
    )

    return redirect('course_management')


# ==========================================
# ACTIVATE / DEACTIVATE COURSE
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def toggle_course_status(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    course.is_active = not course.is_active
    course.save(update_fields=['is_active', 'updated_at'])

    if course.is_active:

        messages.success(
            request,
            f'{course.name} has been activated successfully.'
        )

    else:

        messages.success(
            request,
            f'{course.name} has been deactivated successfully.'
        )

    return redirect('course_management')


# ==========================================
# COURSE DETAILS
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def course_details(request, course_id):

    course = get_object_or_404(
        Course.objects.prefetch_related('lecturers__user'),
        id=course_id
    )

    # Count students registered for this course
    total_students = StudentProfile.objects.filter(
        course=course.name
    ).count()

    # Count course learning materials
    total_materials = CourseMaterial.objects.filter(
        course=course
    ).count()

    # Count course learning topics
    total_topics = LearningTopic.objects.filter(
        course=course
    ).count()

    return render(
        request,
        'core/course_details.html',
        {
            'course': course,
            'total_students': total_students,
            'total_materials': total_materials,
            'total_topics': total_topics,
        }
    )    
    

# ==========================================
# COURSE LEARNING MATERIALS
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def course_learning_materials(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    materials = CourseMaterial.objects.filter(
        course=course
    ).order_by('-uploaded_at')

    total_materials = materials.count()

    return render(
        request,
        'core/course_learning_materials.html',
        {
            'course': course,
            'materials': materials,
            'total_materials': total_materials,
        }
    )
    
# ==========================================
# COURSE LEARNING TOPICS
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def course_learning_topics(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    search_query = request.GET.get('q', '').strip()

    topics = LearningTopic.objects.filter(
        course=course
    ).order_by('order', 'id')

    if search_query:
        topics = topics.filter(
            Q(title__icontains=search_query)
            | Q(description__icontains=search_query)
        )

    total_topics = topics.count()

    return render(
        request,
        'core/course_learning_topics.html',
        {
            'course': course,
            'topics': topics,
            'total_topics': total_topics,
            'search_query': search_query,
        }
    )
    

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def add_learning_topic(request, course_id):

    course = get_object_or_404(Course, id=course_id)

    if request.method == 'POST':
        form = LearningTopicForm(request.POST)

        if form.is_valid():
            topic = form.save(commit=False)
            topic.course = course
            topic.save()

            messages.success(
                request,
                f'"{topic.title}" was added successfully.'
            )

            return redirect(
                'course_learning_topics',
                course_id=course.id
            )

    else:
        form = LearningTopicForm()

    return render(
        request,
        'core/add_learning_topic.html',
        {
            'form': form,
            'course': course,
        }
    )
    
    
@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def edit_learning_topic(request, topic_id):

    topic = get_object_or_404(
        LearningTopic.objects.select_related('course'),
        id=topic_id
    )

    if request.method == 'POST':
        form = LearningTopicForm(request.POST, instance=topic)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                f'"{topic.title}" was updated successfully.'
            )

            return redirect(
                'course_learning_topics',
                course_id=topic.course.id
            )

    else:
        form = LearningTopicForm(instance=topic)

    return render(
        request,
        'core/edit_learning_topic.html',
        {
            'form': form,
            'topic': topic,
            'course': topic.course,
        }
    )
    
    
@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def delete_learning_topic(request, topic_id):

    topic = get_object_or_404(
        LearningTopic.objects.select_related('course'),
        id=topic_id
    )

    course_id = topic.course.id
    topic_title = topic.title

    topic.delete()

    messages.success(
        request,
        f'"{topic_title}" and its associated learning materials and exercises were deleted successfully.'
    )

    return redirect(
        'course_learning_topics',
        course_id=course_id
    )

    
# ==========================================
# COURSE ENROLLMENT MANAGEMENT
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def course_enrollment(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    search_query = request.GET.get('q', '').strip()

    students = StudentProfile.objects.filter(
        course=course.name
    ).select_related(
        'user'
    ).order_by('-registration_date')

    if search_query:

        students = students.filter(
            Q(user__username__icontains=search_query)
            | Q(user__first_name__icontains=search_query)
            | Q(user__last_name__icontains=search_query)
            | Q(user__email__icontains=search_query)
        )

    total_students = students.count()

    return render(
        request,
        'core/course_enrollment.html',
        {
            'course': course,
            'students': students,
            'total_students': total_students,
            'search_query': search_query
        }
    )





# ==========================================
# COURSE MATERIAL MANAGEMENT
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def course_material_management(request):

    search_query = request.GET.get('q', '').strip()

    materials = CourseMaterial.objects.select_related(
        'course',
        'uploaded_by'
    ).order_by('-uploaded_at')

    if search_query:
        materials = materials.filter(
            Q(title__icontains=search_query)
            | Q(description__icontains=search_query)
            | Q(course__name__icontains=search_query)
            | Q(course__course_code__icontains=search_query)
        )

    return render(
        request,
        'core/course_material_management.html',
        {
            'materials': materials,
            'search_query': search_query
        }
    )
    
    

# ==========================================
# VIEW ASSIGNED LECTURERS
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def course_assigned_lecturers(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    search_query = request.GET.get('q', '').strip()
    name_search = Q()

    lecturers = course.lecturers.all().select_related(
        'user'
    ).order_by('user__first_name', 'user__last_name')

    if search_query:

    # Support searching by full name
        name_search = Q()

    for word in search_query.split():

        name_search &= (
            Q(user__first_name__icontains=word)
            | Q(user__last_name__icontains=word)
        )

    lecturers = lecturers.filter(
        Q(user__username__icontains=search_query)
        | Q(user__email__icontains=search_query)
        | name_search
    )
    total_lecturers = lecturers.count()

    return render(
        request,
        'core/course_assigned_lecturers.html',
        {
            'course': course,
            'lecturers': lecturers,
            'total_lecturers': total_lecturers,
            'search_query': search_query
        }
    )



# ==========================================
# UPLOAD COURSE MATERIAL
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
def upload_course_material(request):

    if request.method == 'POST':
        form = CourseMaterialForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():
            material = form.save(commit=False)
            material.uploaded_by = request.user
            material.save()

            messages.success(
                request,
                'Course material uploaded successfully.'
            )

            return redirect('course_material_management')

    else:
        form = CourseMaterialForm()

    return render(
        request,
        'core/upload_course_material.html',
        {
            'form': form
        }
    )
    
    
# ==========================================
# APPROVED ADMINISTRATOR STAFF MANAGEMENT
# ==========================================

@login_required(login_url='administrator_login')
@user_passes_test(
    is_approved_administrator,
    login_url='administrator_login'
)
def administrator_staff_management(request):

    search_query = request.GET.get('q', '').strip()

    # Administrators can only see staff they registered.
    staff_members = StaffProfile.objects.filter(
        registered_by=request.user
    ).select_related(
        'user',
        'registered_by'
    )

    if search_query:

        staff_members = staff_members.filter(
            Q(user__username__icontains=search_query)
            | Q(user__first_name__icontains=search_query)
            | Q(user__last_name__icontains=search_query)
            | Q(user__email__icontains=search_query)
            | Q(phone__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(position__icontains=search_query)
        )

    staff_members = staff_members.order_by('-registration_date')

    return render(
        request,
        'core/administrator_staff_management.html',
        {
            'staff_members': staff_members,
            'search_query': search_query
        }
    )


@login_required(login_url='administrator_login')
def administrator_lecturer_management(request):

    # Confirm that the user is an approved Administrator.
    administrator_profile = getattr(
        request.user,
        'administrator_profile',
        None
    )

    if (
        administrator_profile is None
        or administrator_profile.approval_status != 'approved'
    ):
        return HttpResponseForbidden(
            'You are not authorized to access Lecturer Management.'
        )

    search_query = request.GET.get('q', '').strip()

    # Administrators can only see lecturers they registered.
    lecturers = LecturerProfile.objects.filter(
        registered_by=request.user
    ).select_related(
        'user',
        'registered_by'
    )

    if search_query:

        lecturers = lecturers.filter(
            Q(user__username__icontains=search_query)
            | Q(user__first_name__icontains=search_query)
            | Q(user__last_name__icontains=search_query)
            | Q(user__email__icontains=search_query)
            | Q(phone__icontains=search_query)
            | Q(department__icontains=search_query)
            | Q(qualification__icontains=search_query)
            | Q(specialization__icontains=search_query)
        )

    lecturers = lecturers.order_by('-registration_date')

    return render(
        request,
        'core/administrator_lecturer_management.html',
        {
            'lecturers': lecturers,
            'search_query': search_query
        }
    )

        
# ==========================================
# APPROVE STAFF MEMBER
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def approve_staff(request, staff_id):

    staff = get_object_or_404(
        StaffProfile,
        id=staff_id
    )

    staff.approval_status = 'approved'
    staff.save(update_fields=['approval_status'])

    staff.user.is_active = True
    staff.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{staff.user.username} has been approved successfully.'
    )

    return redirect('staff_management')


@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def approve_lecturer(request, lecturer_id):

    lecturer = get_object_or_404(
        LecturerProfile,
        id=lecturer_id
    )

    lecturer.approval_status = 'approved'
    lecturer.save(update_fields=['approval_status'])

    lecturer.user.is_active = True
    lecturer.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{lecturer.user.username} has been approved successfully.'
    )

    return redirect('lecturer_management')



# ==========================================
# REJECT STAFF MEMBER
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reject_staff(request, staff_id):

    staff = get_object_or_404(
        StaffProfile,
        id=staff_id
    )

    staff.approval_status = 'rejected'
    staff.save(update_fields=['approval_status'])

    staff.user.is_active = False
    staff.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{staff.user.username} has been rejected.'
    )

    return redirect('staff_management')


@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reject_lecturer(request, lecturer_id):

    lecturer = get_object_or_404(
        LecturerProfile,
        id=lecturer_id
    )

    lecturer.approval_status = 'rejected'
    lecturer.save(update_fields=['approval_status'])

    lecturer.user.is_active = False
    lecturer.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{lecturer.user.username} has been rejected.'
    )

    return redirect('lecturer_management')


# ==========================================
# DEACTIVATE STAFF MEMBER
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def deactivate_staff(request, staff_id):

    staff = get_object_or_404(
        StaffProfile,
        id=staff_id
    )

    if staff.approval_status != 'approved':

        messages.error(
            request,
            'Only approved staff members can be deactivated.'
        )

        return redirect('staff_management')

    staff.user.is_active = False
    staff.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{staff.user.username} has been deactivated.'
    )

    return redirect('staff_management')


@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def deactivate_lecturer(request, lecturer_id):

    lecturer = get_object_or_404(
        LecturerProfile,
        id=lecturer_id
    )

    if lecturer.approval_status != 'approved':

        messages.error(
            request,
            'Only approved lecturers can be deactivated.'
        )

        return redirect('lecturer_management')

    lecturer.user.is_active = False
    lecturer.user.save(update_fields=['is_active'])

    messages.warning(
        request,
        f'{lecturer.user.username} has been deactivated.'
    )

    return redirect('lecturer_management')


# ==========================================
# REACTIVATE STAFF MEMBER
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reactivate_staff(request, staff_id):

    staff = get_object_or_404(
        StaffProfile,
        id=staff_id
    )

    if staff.approval_status != 'approved':

        messages.error(
            request,
            'Only approved staff members can be reactivated.'
        )

        return redirect('staff_management')

    staff.user.is_active = True
    staff.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{staff.user.username} has been reactivated.'
    )

    return redirect('staff_management')


# ==========================================
# REACTIVATE LECTURER
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def reactivate_lecturer(request, lecturer_id):

    lecturer = get_object_or_404(
        LecturerProfile,
        id=lecturer_id
    )

    if lecturer.approval_status != 'approved':

        messages.error(
            request,
            'Only approved lecturers can be reactivated.'
        )

        return redirect('lecturer_management')

    lecturer.user.is_active = True
    lecturer.user.save(update_fields=['is_active'])

    messages.success(
        request,
        f'{lecturer.user.username} has been reactivated.'
    )

    return redirect('lecturer_management')


# ==========================================
# PERMANENTLY DELETE STAFF MEMBER
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def delete_staff(request, staff_id):

    staff = get_object_or_404(
        StaffProfile,
        id=staff_id
    )

    username = staff.user.username

    staff.user.delete()

    messages.success(
        request,
        f'{username} has been permanently deleted.'
    )

    return redirect('staff_management')


# ==========================================
# PERMANENTLY DELETE LECTURER
# ==========================================

@login_required(login_url='superadmin_login')
@user_passes_test(is_superadmin, login_url='superadmin_login')
@require_POST
def delete_lecturer(request, lecturer_id):

    lecturer = get_object_or_404(
        LecturerProfile,
        id=lecturer_id
    )

    username = lecturer.user.username

    lecturer.user.delete()

    messages.success(
        request,
        f'{username} has been permanently deleted.'
    )

    return redirect('lecturer_management')


def csrf_failure(request, reason=""):

    return render(
        request,
        'core/csrf_error.html',
        status=403
    )




