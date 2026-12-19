
from django import forms
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import User
from django.db import transaction
from django.contrib.auth.forms import (
    UserCreationForm,
    PasswordResetForm
)

from .models import (
    AdministratorProfile,
    StaffProfile,
    StudentProfile,
    LecturerProfile,
    Course,
    CourseMaterial,
    LearningTopic,
    PracticalExercise,
    GENDER_CHOICES
)




# ==========================================
# STUDENT REGISTRATION FORM
# ==========================================

class StudentRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)
    
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    phone = forms.CharField(
        max_length=20,
        required=True
    )

    course = forms.ChoiceField(
    choices=[],
    required=True,
    widget=forms.Select(attrs={
        'class': 'form-control'
    })
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        
        self.fields['course'].choices = [
            (course.name, course.name)
            for course in Course.objects.filter(
                is_active=True
            ).order_by('name')
        ]
        
    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2',
        ]
        
    def clean_username(self):

        username = self.cleaned_data['username'].strip()

        if User.objects.filter(
            username__iexact=username
        ).exists():

            raise forms.ValidationError(
                'This username is already taken. '
                'Please choose another username.'
            )

        return username


# ==========================================
# ADMINISTRATOR SIGNUP FORM
# ==========================================

class AdministratorSignupForm(UserCreationForm):

    email = forms.EmailField(required=True)
    
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    phone = forms.CharField(
        max_length=20,
        required=True
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email'].strip()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'This email address is already registered.'
            )

        return email
    
    
    def clean_username(self):

        username = self.cleaned_data['username'].strip()

        if User.objects.filter(
            username__iexact=username
        ).exists():

            raise forms.ValidationError(
                'This username is already taken. '
                'Please choose another username.'
            )

        return username
    

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data['email']
        user.is_active = False

        if commit:
            user.save()

            AdministratorProfile.objects.create(
                user=user,
                phone=self.cleaned_data['phone'],
                gender=self.cleaned_data['gender'],
                approval_status='pending'
            )

# ==========================================
# STAFF REGISTRATION FORM
# ==========================================

class StaffRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)
    
    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    phone = forms.CharField(
        max_length=20,
        required=True
    )

    department = forms.CharField(
        max_length=150,
        required=True
    )

    position = forms.CharField(
        max_length=150,
        required=True
    )

    native_home = forms.CharField(
        max_length=150,
        required=False
    )

    state_of_origin = forms.CharField(
        max_length=100,
        required=False
    )

    local_government_area = forms.CharField(
        max_length=100,
        required=False
    )

    current_residential_address = forms.CharField(
        widget=forms.Textarea,
        required=False
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email'].strip()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'This email address is already registered.'
            )

        return email
    
    def clean_username(self):

        username = self.cleaned_data['username'].strip()

        if User.objects.filter(
            username__iexact=username
        ).exists():

            raise forms.ValidationError(
                'This username is already taken. '
                'Please choose another username.'
            )

        return username

    @transaction.atomic
    def save(self, commit=True, registered_by=None):

        user = super().save(commit=False)

        user.email = self.cleaned_data['email']
        user.is_active = False

        if commit:
            user.save()

            StaffProfile.objects.create(
                user=user,
                phone=self.cleaned_data['phone'],
                gender=self.cleaned_data['gender'],
                department=self.cleaned_data['department'],
                position=self.cleaned_data['position'],
                native_home=self.cleaned_data['native_home'],
                state_of_origin=self.cleaned_data['state_of_origin'],
                local_government_area=self.cleaned_data['local_government_area'],
                current_residential_address=self.cleaned_data[
                    'current_residential_address'
                ],
                registered_by=registered_by,
                approval_status='pending'
            )

        return user
    
    

# ==========================================
# LECTURER REGISTRATION FORM
# ==========================================

class LecturerRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)

    phone = forms.CharField(
        max_length=20,
        required=True
    )

    gender = forms.ChoiceField(
        choices=GENDER_CHOICES,
        required=True,
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    department = forms.CharField(
        max_length=150,
        required=True
    )

    qualification = forms.CharField(
        max_length=150,
        required=True
    )

    specialization = forms.CharField(
        max_length=150,
        required=True
    )

    native_home = forms.CharField(
        max_length=150,
        required=False
    )

    state_of_origin = forms.CharField(
        max_length=100,
        required=False
    )

    local_government_area = forms.CharField(
        max_length=100,
        required=False
    )

    current_residential_address = forms.CharField(
        widget=forms.Textarea,
        required=False
    )

    profile_image = forms.ImageField(
        required=False
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2',
        ]

    def clean_email(self):
        email = self.cleaned_data['email'].strip()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'This email address is already registered.'
            )

        return email

    def clean_username(self):
        username = self.cleaned_data['username'].strip()

        if User.objects.filter(
            username__iexact=username
        ).exists():

            raise forms.ValidationError(
                'This username is already taken. '
                'Please choose another username.'
            )

        return username

    @transaction.atomic
    def save(self, commit=True, registered_by=None):

        user = super().save(commit=False)

        user.email = self.cleaned_data['email']
        user.is_active = False

        if commit:
            user.save()

            LecturerProfile.objects.create(
                user=user,
                phone=self.cleaned_data['phone'],
                gender=self.cleaned_data['gender'],
                department=self.cleaned_data['department'],
                qualification=self.cleaned_data['qualification'],
                specialization=self.cleaned_data['specialization'],
                native_home=self.cleaned_data['native_home'],
                state_of_origin=self.cleaned_data['state_of_origin'],
                local_government_area=self.cleaned_data[
                    'local_government_area'
                ],
                current_residential_address=self.cleaned_data[
                    'current_residential_address'
                ],
                profile_image=self.cleaned_data.get('profile_image'),
                registered_by=registered_by,
                approval_status='pending'
            )

        return user

    
# ==========================================
# STAFF ACCOUNT UPDATE FORM
# ==========================================

class StaffAccountUpdateForm(forms.ModelForm):

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'email',
        ]

    def clean_email(self):

        email = self.cleaned_data['email'].strip()

        if User.objects.filter(
            email__iexact=email
        ).exclude(
            pk=self.instance.pk
        ).exists():

            raise forms.ValidationError(
                'This email address is already registered.'
            )

        return email


# ==========================================
# STAFF PROFILE UPDATE FORM
# ==========================================

class StaffProfileUpdateForm(forms.ModelForm):

    class Meta:
        model = StaffProfile

        fields = [
            'phone',
            'native_home',
            'state_of_origin',
            'local_government_area',
            'current_residential_address',
            'profile_image',
        ]

        widgets = {
            'current_residential_address': forms.Textarea(
                attrs={
                    'rows': 4,
                    'placeholder': 'Enter your residential address'
                }
            ),
        }

        


# ==========================================
# STUDENT PASSWORD RESET FORM
# ==========================================

class StudentPasswordResetForm(PasswordResetForm):

    def get_users(self, email):
        users = super().get_users(email)

        return (
            user for user in users
            if not user.is_superuser
        )


# ==========================================
# SUPER ADMINISTRATOR PASSWORD RESET FORM
# ==========================================

class SuperAdminPasswordResetForm(PasswordResetForm):

    def get_users(self, email):
        users = super().get_users(email)

        return (
            user for user in users
            if user.is_superuser
        )


# ==========================================
# ADMINISTRATOR PASSWORD RESET FORM
# ==========================================

class AdministratorPasswordResetForm(PasswordResetForm):

    def get_users(self, email):
        users = super().get_users(email)

        return (
            user for user in users
            if (
                not user.is_superuser
                and hasattr(user, 'administrator_profile')
                and user.administrator_profile.approval_status == 'approved'
            )
        )
  
  
class StaffPasswordResetForm(PasswordResetForm):

    def get_users(self, email):
        users = super().get_users(email)

        return (
            user for user in users
            if (
                not user.is_superuser
                and hasattr(user, 'staff_profile')
                and user.staff_profile.approval_status == 'approved'
            )
        )
      

# ==========================================
# STAFF PASSWORD CHANGE FORM
# ==========================================

class StaffPasswordChangeForm(PasswordChangeForm):

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        self.fields['old_password'].widget.attrs.update({
            'placeholder': 'Enter your current password',
            'class': 'form-control'
        })

        self.fields['new_password1'].widget.attrs.update({
            'placeholder': 'Enter your new password',
            'class': 'form-control'
        })

        self.fields['new_password2'].widget.attrs.update({
            'placeholder': 'Confirm your new password',
            'class': 'form-control'
        })
        
        
# ==========================================
# COURSE MANAGEMENT FORM
# ==========================================

class CourseForm(forms.ModelForm):
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['lecturers'].queryset = LecturerProfile.objects.filter(
            approval_status='approved',
            user__is_active=True
        ).select_related('user').order_by('user__first_name')

    class Meta:
        model = Course

        fields = [
            'name',
            'course_code',
            'description',
            'department',
            'lecturers',
            'is_active',
        ]

        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course name'
            }),

            'course_code': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter course code'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter course description'
            }),

            'department': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter department'
            }),

            'lecturers': forms.SelectMultiple(attrs={
                'class': 'form-control'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }
        
        


# ==========================================
# COURSE MATERIAL FORM
# ==========================================

class CourseMaterialForm(forms.ModelForm):

    topic = forms.ModelChoiceField(
        queryset=LearningTopic.objects.filter(is_active=True),
        required=False,
        empty_label="Select a learning topic (optional)",
        widget=forms.Select(attrs={
            'class': 'form-control'
        })
    )

    class Meta:
        model = CourseMaterial

        fields = [
            'course',
            'topic',
            'title',
            'description',
            'file',
            'is_active',
        ]

        widgets = {
            'course': forms.Select(attrs={
                'class': 'form-control'
            }),

            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter material title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter material description'
            }),

            'file': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }

    def clean(self):
        cleaned_data = super().clean()

        course = cleaned_data.get('course')
        topic = cleaned_data.get('topic')

        if topic and course and topic.course_id != course.id:
            self.add_error(
                'topic',
                'Please select a topic belonging to the selected course.'
            )

        return cleaned_data 
    
           
# ==========================================
# LEARNING TOPIC FORM
# ==========================================

class LearningTopicForm(forms.ModelForm):

    class Meta:
        model = LearningTopic

        fields = [
            'title',
            'description',
            'order',
            'is_active',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter learning topic title'
            }),

            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe this learning topic'
            }),

            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


# ==========================================
# PRACTICAL EXERCISE FORM
# ==========================================

class PracticalExerciseForm(forms.ModelForm):

    class Meta:
        model = PracticalExercise

        fields = [
            'title',
            'instructions',
            'language',
            'starter_code',
            'expected_output',
            'order',
            'is_active',
        ]

        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter exercise title'
            }),

            'instructions': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 5,
                'placeholder': 'Enter practical exercise instructions'
            }),

            'language': forms.Select(attrs={
                'class': 'form-control'
            }),

            'starter_code': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 8,
                'placeholder': 'Enter starter code (optional)'
            }),

            'expected_output': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Enter expected output (optional)'
            }),

            'order': forms.NumberInput(attrs={
                'class': 'form-control',
                'min': 1
            }),

            'is_active': forms.CheckboxInput(attrs={
                'class': 'form-check-input'
            }),
        }


