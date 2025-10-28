# admin.py

from django.contrib import admin
from .models import Person  # Import the correct model

@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    # Fields to display on the main list page
    list_display = (
        'name', 
        'email', 
        'mobile_no', 
        'age', 
        'gender',
        'agree' # Corresponds to the 'agree' BooleanField
    )
    
    # Fields to use as links to the detail view
    list_display_links = (
        'name',
        'email'
    )
    
    # Fields to filter the list by
    list_filter = (
        'gender', 
        'agree'
    )
    
    # Fields to search across
    search_fields = (
        'name', 
        'email', 
        'mobile_no'
    )
    
    # Fields to group in the detail view
    fieldsets = (
        ('Personal Information', {
            # Including 'profile_image' for upload
            'fields': ('name', 'age', 'gender', 'profile_image'),
        }),
        ('Contact Details', {
            'fields': ('email', 'mobile_no', 'address'),
        }),
        ('Other Data', {
            # Including 'interests' and 'agree'
            'fields': ('interests', 'agree'),
        }),
    )