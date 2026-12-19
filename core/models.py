
from django.db import models
from django.contrib.auth.models import User

GENDER_CHOICES = [
    ('Male', 'Male'),
    ('Female', 'Female'),
]


class StudentProfile(models.Model):

    APPROVAL_STATUS = [
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    phone = models.CharField(max_length=20)
    
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=False,
        null=True
    )

    course = models.CharField(max_length=150)

    # Residential and origin information
    native_home = models.CharField(
    max_length=100,
    blank=True,
    default=''
    )

    state_of_origin = models.CharField(
    max_length=100,
    blank=True,
    default=''
    )

    local_government_area = models.CharField(
    max_length=100,
    blank=True,
    default=''
    )

    current_residential_address = models.TextField(
        blank=True,
        null=True
    )

    approval_status = models.CharField(
        max_length=20,
        choices=APPROVAL_STATUS,
        default='pending'
    )

    registration_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.user.username

class SuperAdminProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='superadmin_profile'
    )

    profile_image = models.ImageField(
        upload_to='admin_profiles/',
        blank=True,
        null=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )
    
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=False,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.user.username} - Super Administrator"
    
    
    
class AdministratorProfile(models.Model):

    APPROVAL_STATUS = [
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='administrator_profile'
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )
    
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=False,
        null=True
    )

    # Residential and origin information
    native_home = models.CharField(max_length=150, blank=True, default='')

    state_of_origin = models.CharField(max_length=100, blank=True, default='')

    local_government_area = models.CharField(max_length=100, blank=True, default='')
    
    current_residential_address = models.TextField(
        blank=True,
        null=True
    )

    profile_image = models.ImageField(
        upload_to='administrator_profiles/',
        blank=True,
        null=True
    )

    approval_status = models.CharField(
        max_length=20,
        choices=APPROVAL_STATUS,
        default='pending'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.user.username} - Administrator"
    
    
class StaffProfile(models.Model):

    APPROVAL_STATUS = [
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='staff_profile'
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )
    
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=False,
        null=True
    )

    department = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    position = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    # Residential and origin information
    native_home = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    state_of_origin = models.CharField(
        max_length=100,
        blank=True,
        default=''
    )

    local_government_area = models.CharField(
        max_length=100,
        blank=True,
        default=''
    )

    current_residential_address = models.TextField(
        blank=True,
        null=True
    )

    profile_image = models.ImageField(
        upload_to='staff_profiles/',
        blank=True,
        null=True
    )

    # Administrator or Super Administrator who registered this staff member
    registered_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='registered_staff'
    )
    approval_status = models.CharField(
        max_length=20,
        choices=APPROVAL_STATUS,
        default='pending'
    )

    registration_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - Staff"
    
    

class LecturerProfile(models.Model):

    APPROVAL_STATUS = [
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('rejected', 'Rejected'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='lecturer_profile'
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )
    
    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES,
        blank=False,
        null=True
    )

    department = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    qualification = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    specialization = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    # Residential and origin information
    native_home = models.CharField(
        max_length=150,
        blank=True,
        default=''
    )

    state_of_origin = models.CharField(
        max_length=100,
        blank=True,
        default=''
    )

    local_government_area = models.CharField(
        max_length=100,
        blank=True,
        default=''
    )

    current_residential_address = models.TextField(
        blank=True,
        null=True
    )

    profile_image = models.ImageField(
        upload_to='lecturer_profiles/',
        blank=True,
        null=True
    )

    # Administrator or Super Administrator who registered this lecturer
    registered_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='registered_lecturers'
    )

    approval_status = models.CharField(
        max_length=20,
        choices=APPROVAL_STATUS,
        default='pending'
    )

    registration_date = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - Lecturer"



class Course(models.Model):

    name = models.CharField(
        max_length=200,
        unique=True
    )

    course_code = models.CharField(
        max_length=30,
        unique=True
    )

    description = models.TextField(
        blank=True
    )

    department = models.CharField(
        max_length=150,
        blank=True
    )

    lecturers = models.ManyToManyField(
        LecturerProfile,
        blank=True,
        related_name='assigned_courses'
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return f"{self.course_code} - {self.name}"
    

# ==========================================
# COURSE MATERIALS
# ==========================================

class CourseMaterial(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='materials'
    )
    
    topic = models.ForeignKey(
        'LearningTopic',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='materials'
    )
    
    
    title = models.CharField(max_length=200)

    description = models.TextField(blank=True)

    file = models.FileField(
        upload_to='course_materials/'
    )

    uploaded_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='uploaded_course_materials'
    )

    is_active = models.BooleanField(default=True)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.title} - {self.course.name}"
    
    
# ==========================================
# LEARNING TOPICS
# ==========================================

class LearningTopic(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='learning_topics'
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    order = models.PositiveIntegerField(
        default=1
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.course.name} - {self.title}"
    
    
# ==========================================
# PRACTICAL EXERCISES
# ==========================================

class PracticalExercise(models.Model):

    LANGUAGE_CHOICES = [
        ('python', 'Python'),
        ('html', 'HTML'),
        ('css', 'CSS'),
        ('javascript', 'JavaScript'),
        ('sql', 'SQL'),
        ('java', 'Java'),
        ('cpp', 'C++'),
        ('c', 'C'),
        ('php', 'PHP'),
        ('other', 'Other'),
    ]

    topic = models.ForeignKey(
        LearningTopic,
        on_delete=models.CASCADE,
        related_name='exercises'
    )

    title = models.CharField(
        max_length=200
    )

    instructions = models.TextField()

    language = models.CharField(
        max_length=30,
        choices=LANGUAGE_CHOICES,
        default='python'
    )

    starter_code = models.TextField(
        blank=True
    )

    expected_output = models.TextField(
        blank=True
    )

    order = models.PositiveIntegerField(
        default=1
    )

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    class Meta:
        ordering = ['order', 'id']

    def __str__(self):
        return f"{self.topic.title} - {self.title}"




    
