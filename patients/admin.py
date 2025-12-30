from django.contrib import admin
from .models import Patient, HealthRecord

admin.site.register(Patient)
admin.site.register(HealthRecord)

#............. home........

# one

from django.contrib import admin
from .models import HospitalSection

@admin.register(HospitalSection)
class HospitalSectionAdmin(admin.ModelAdmin):
    list_display = (
        'main_title',
        'heading',
        'is_active',
        'created_at'
    )
    list_filter = ('is_active',)
    search_fields = ('main_title', 'heading')

# two

from django.contrib import admin
from .models import CarouselSlide

@admin.register(CarouselSlide)
class CarouselSlideAdmin(admin.ModelAdmin):
    list_display = ('title', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active',)

# three

from django.contrib import admin
from .models import SmartHealthcareSection

@admin.register(SmartHealthcareSection)
class SmartHealthcareSectionAdmin(admin.ModelAdmin):
    list_display = ('main_title', 'is_active', 'created_at')
    list_editable = ('is_active',)
    search_fields = ('main_title',)

# four

from django.contrib import admin
from .models import TrustedHospitalSection

@admin.register(TrustedHospitalSection)
class TrustedHospitalSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'content_title', 'is_active', 'order', 'created_at')
    list_editable = ('is_active', 'order')
    search_fields = ('title', 'content_title')
    list_filter = ('is_active',)

# five

from django.contrib import admin
from .models import FeatureSection

@admin.register(FeatureSection)
class FeatureSectionAdmin(admin.ModelAdmin):
    list_display = ('main_title', 'is_active', 'order', 'created_at')
    list_editable = ('is_active', 'order')
    search_fields = ('main_title', 'description')
    list_filter = ('is_active',)


# .......doctor..........

# one

from django.contrib import admin
from .models import DoctorPortalSection

@admin.register(DoctorPortalSection)
class DoctorPortalSectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_active', 'order', 'created_at')
    list_editable = ('is_active', 'order')
    search_fields = ('title',)

# two

from django.contrib import admin
from .models import PortalView

@admin.register(PortalView)
class PortalViewAdmin(admin.ModelAdmin):
    list_display = ('heading', 'created_at')
    search_fields = ('heading',)
    list_filter = ('created_at',)


# three

from django.contrib import admin
from .models import DoctorPortalIntro

@admin.register(DoctorPortalIntro)
class DoctorPortalIntroAdmin(admin.ModelAdmin):
    list_display = ('heading', 'is_active', 'created_at')
    search_fields = ('heading',)
    list_filter = ('is_active',)


# .............about............

#........ one.....

from django.contrib import admin
from .models import AboutUsSection

@admin.register(AboutUsSection)
class AboutUsSectionAdmin(admin.ModelAdmin):
    list_display = ('heading', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('heading',)

#........ two.....

from django.contrib import admin
from .models import MissionVision

@admin.register(MissionVision)
class MissionVisionAdmin(admin.ModelAdmin):
    list_display = ('mission_title', 'vision_title', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('mission_title', 'vision_title')

# three

from django.contrib import admin
from .models import FAQ

@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'order', 'is_active', 'created_at')
    list_editable = ('order', 'is_active')
    search_fields = ('question',)
    list_filter = ('is_active',)
