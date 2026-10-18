from django import forms
#from .models import PreOrder


#class PreBookingForm(forms.ModelForm):

    #class Meta:
        #model = PreBooking
        #fields = '__all__'


from django import forms
from .models import AdminSettings


class AdminSettingsForm(forms.ModelForm):

    class Meta:
        model = AdminSettings
        fields = [
            "phone",
            "two_factor_auth",
            "login_session_protection",
            "new_preorder_notifications",
            "worker_status_updates",
            "delivery_reminders",
            "urgent_attention_alerts",
            "theme",
            "date_format",
            "allow_worker_management",
            "allow_order_management",
        ]
