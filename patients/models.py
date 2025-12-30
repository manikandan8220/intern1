from django.db import models
from django.utils import timezone


class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other')
    ]

    name = models.CharField(max_length=200)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    contact = models.CharField(max_length=20)
    address = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return self.name


class HealthRecord(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    heart_rate = models.PositiveIntegerField()
    blood_pressure = models.CharField(max_length=50)
    sugar_level = models.PositiveIntegerField()
    temperature = models.FloatField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.patient.name} - Health Record"




# .........home............

# one

from django.db import models
class HospitalSection(models.Model):
    main_title = models.CharField(max_length=200)
    sub_title = models.CharField(max_length=300)
    heading = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='hospital/')
    login_url = models.URLField(default='/login/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.main_title

# two

from django.db import models
class CarouselSlide(models.Model):
    title = models.CharField(max_length=200)
    subtitle = models.CharField(max_length=300)
    image = models.ImageField(
        upload_to='carousel/',
        blank=False,
        null=False
    )
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

# three

from django.db import models
class SmartHealthcareSection(models.Model):
    main_title = models.CharField(max_length=200)
    main_subtitle = models.TextField()
    left_title = models.CharField(max_length=200)
    left_description = models.TextField()
    image = models.ImageField(upload_to='smart_healthcare/')
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.main_title

# four

from django.db import models
class TrustedHospitalSection(models.Model):
    title = models.CharField(max_length=200, default="Trusted by Leading Hospitals")
    subtitle = models.TextField(default="Advanced monitoring solutions...")
    image = models.ImageField(upload_to='trusted_hospitals/')
    content_title = models.CharField(max_length=200, default="Why Hospitals Trust This System")
    content_description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    order = models.PositiveIntegerField(default=0, help_text="Order of display")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

# five

from django.db import models
class FeatureSection(models.Model):
    main_title = models.CharField(max_length=200)
    description = models.TextField(help_text="15-20 words recommended")
    button_text = models.CharField(max_length=50, default="Login")
    button_url = models.URLField(default="/login/")
    image = models.ImageField(upload_to='feature_images/')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']
        verbose_name = "Feature Section"
        verbose_name_plural = "Feature Sections"

    def __str__(self):
        return self.main_title


# .......doctor..........

# one

from django.db import models
class DoctorPortalSection(models.Model):
    title = models.CharField(max_length=200, default="Doctor Clinical Portal")
    subtitle = models.TextField(default="A secure medical workspace for doctors to monitor patient health...")
    background_image = models.ImageField(upload_to='doctor_portal/')
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=1)  
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.title

# .......two.......

from django.db import models
class PortalView(models.Model):
    heading = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='doctor_portal/')

    button_primary_text = models.CharField(max_length=50)
    button_primary_url = models.URLField()

    button_secondary_text = models.CharField(max_length=50)
    button_secondary_url = models.URLField()

    feature_1 = models.CharField(max_length=100)
    feature_2 = models.CharField(max_length=100)
    feature_3 = models.CharField(max_length=100)
    feature_4 = models.CharField(max_length=100)

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.heading

# three

from django.db import models
class DoctorPortalIntro(models.Model):
    heading = models.CharField(
        max_length=200,
        default="Doctor Portal"
    )

    description = models.TextField()

    point_1 = models.CharField(
        max_length=100,
        default="Take Care"
    )
    point_2 = models.CharField(
        max_length=100,
        default="Dr. Devi Prasad Shetty"
    )
    point_3 = models.CharField(
        max_length=100,
        default="Founder and Chairman"
    )

    image = models.ImageField(
        upload_to='doctor_portal/'
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.heading



# .............about............

#........ one.....

from django.db import models
class AboutUsSection(models.Model):
    heading = models.CharField(max_length=200, default="About Us")
    description = models.TextField()

    image_1 = models.ImageField(upload_to='about/')
    image_2 = models.ImageField(upload_to='about/')
    image_3 = models.ImageField(upload_to='about/')
    image_4 = models.ImageField(upload_to='about/')

    button_primary_text = models.CharField(max_length=50, default="Explore Services")
    button_primary_url = models.URLField(default="#")

    button_secondary_text = models.CharField(max_length=50, default="Contact Us")
    button_secondary_url = models.URLField(default="#")

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.heading


#........ two.....

from django.db import models
class MissionVision(models.Model):
    mission_title = models.CharField(
        max_length=100,
        default="Our Mission"
    )
    mission_description = models.TextField()

    vision_title = models.CharField(
        max_length=100,
        default="Our Vision"
    )
    vision_description = models.TextField()

    image = models.ImageField(
        upload_to='about/'
    )

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return "Mission & Vision Section"

# three

from django.db import models
class FAQ(models.Model):
    question = models.CharField(max_length=255)
    answer = models.TextField()

    order = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return self.question
