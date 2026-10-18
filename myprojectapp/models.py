from django.db import models

# Create your models here.
from django.db import models
from django.utils import timezone



from django.db import models

class Workers(models.Model):

    WORK_CHOICES = (
        ('Cutwork/Embroidery', 'Cutwork/Embroidery'),
        ('Handwork/Applique', 'Handwork/Applique'),
        ('Readymade', 'Readymade'),
    )

    STATUS_CHOICES = (
        ('Available', 'Available'),
        ('Busy', 'Busy'),
        ('Inactive', 'Inactive'),
    )

    name = models.CharField(max_length=100)

    personal_id = models.CharField(
        max_length=50,
        unique=True,
        null=True,
        blank=True
    )

    phone = models.CharField(max_length=15)

    address = models.CharField(max_length=100)

    work_type = models.CharField(
        max_length=100,
        choices=WORK_CHOICES,
        default='Cutwork/Embroidery'
    )

    salary = models.CharField(max_length=100)

    experience = models.PositiveIntegerField(default=0)

    joining_date = models.DateField(default=timezone.now)

    assigned_by = models.CharField(
    max_length=100,
    default="Admin"
)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Available'
    )

    photo = models.ImageField(
        upload_to='worker_photos/',
        blank=True,
        null=True
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.name


from django.db import models

class customer(models.Model):
    order_id = models.CharField(max_length=20, unique=True)

    customer_name = models.CharField(max_length=100)
    customer_phone = models.CharField(max_length=20)
    address = models.CharField(max_length=100)
    product_code = models.CharField(max_length=50)
    product_description = models.TextField(default="")

    fabric_type = models.CharField(max_length=100)
    design_work_details = models.TextField()

    order_received_date = models.DateField(default=timezone.now)
    promised_delivery_date = models.DateField(default=timezone.now)
    advance_amount = models.DecimalField(
    max_digits=10,
    decimal_places=2,
    default=0
    )
    balance_amount = models.DecimalField(
    max_digits=10,
    decimal_places=2,
    default=0
    )

    customer_notes = models.TextField(blank=True, null=True)

    reference_image = models.ImageField(
        upload_to='reference_images/',
        blank=True,
        null=True
    )

    def __str__(self):
        return self.order_id


class OrderStatus(models.Model):

    STATUS_CHOICES = [
        ('Prebooking Received', 'Prebooking Received'),
        ('Fabric Sent to Worker', 'Fabric Sent to Worker'),
        ('Worker Accepted', 'Worker Accepted'),
        ('Fabric Received','Fabric Received'),
        ('Work Started', 'Work Started'),
        ('Work In Progress', 'Work In Progress'),
        ('Work Completed by Worker', 'Work Completed by Worker'),
        ('Received by Fabroses', 'Received by Fabroses'),
        ('Quality Checking', 'Quality Checking'),
        ('Alteration Required', 'Alteration Required'),
        ('Ready for Dispatch', 'Ready for Dispatch'),
        ('Dispatched', 'Dispatched'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
    ]

    id = models.AutoField(primary_key=True)

    order = models.ForeignKey(
        customer,
        on_delete=models.CASCADE,
        to_field='order_id',
        db_column='order_id'
    )

    status = models.CharField(
        max_length=40,
        choices=STATUS_CHOICES,
        default='Prebooking Received'
    )

    updated_at = models.DateTimeField(auto_now=True)

    remarks = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.order.order_id} - {self.status}"
    
from django.db import models
from django.utils import timezone

class assigned_Work(models.Model):

    STATUS_CHOICES = (
        ('Assigned', 'Assigned'),
        ('Fabric Send', 'Fabric Send'),
        ('Accepted by Worker', 'Accepted by Worker'),
        ('Work Started', 'Work Started'),
        ('In Progress', 'In Progress'),
        ('Quality Checking', 'Quality Checking'),
        ('Work Completed', 'Work Completed'),
        ('Ready for Delivery', 'Ready for Delivery'),
        ('Delivered', 'Delivered'),
        ('Cancelled', 'Cancelled'),
        ('On Hold', 'On Hold'),
        ('Returned for Rework', 'Returned for Rework'),
    )

    customer = models.ForeignKey(
        customer,
        on_delete=models.CASCADE
    )

    worker = models.ForeignKey(
        Workers,
        on_delete=models.CASCADE
    )

    assigned_date = models.DateField(default=timezone.now)

    expected_completion_date = models.DateField(
        default=timezone.now
    )

    work_status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='Assigned'
    )

    remarks = models.TextField(
        blank=True,
        null=True
    )

    completion_date = models.DateField(
        blank=True,
        null=True
    )

    priority = models.CharField(
        max_length=20,
        choices=(
            ('Low', 'Low'),
            ('Medium', 'Medium'),
            ('High', 'High')
        ),
        default='Medium'
    )

    assigned_by = models.CharField(
        max_length=100
    )

    payment_status = models.CharField(
        max_length=20,
        choices=(
            ('Pending', 'Pending'),
            ('Paid', 'Paid'),
        ),
        default='Pending'
    )

    work_type = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    fabric_quantity = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        blank=True,
        null=True
    )

    fabric_details = models.TextField(
        blank=True,
        null=True
    )

    fabric_sent_date = models.DateField(
        blank=True,
        null=True
    )

    special_instructions = models.TextField(
        blank=True,
        null=True
    )

    work_reference_image = models.ImageField(
        upload_to='work_references/',
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.customer.order_id} - {self.worker.name}"

    
class WorkStartDetails(models.Model):

    assigned_work = models.OneToOneField(
        assigned_Work,
        on_delete=models.CASCADE,
        related_name='start_details'
    )

    order = models.ForeignKey(
        customer,
        on_delete=models.CASCADE,
        related_name='work_start_details'
    )

    worker = models.ForeignKey(
        Workers,
        on_delete=models.CASCADE,
        related_name='work_start_details'
    )

    worker_name = models.CharField(
        max_length=100
    )

    work_started_date = models.DateField()

    work_started_time = models.TimeField()

    estimated_finishing_date = models.DateField()

    estimated_finishing_time = models.TimeField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.order.order_id} - {self.worker.name}"

    

class WorkerProgressDetails(models.Model):

     assigned_work = models.ForeignKey(
        assigned_Work,
        on_delete=models.CASCADE,
        related_name="progress_updates"
    )

     order = models.ForeignKey(
        customer,
        on_delete=models.CASCADE,
        related_name="worker_progress_updates"
    )

     worker = models.ForeignKey(
        Workers,
        on_delete=models.CASCADE,
        related_name="progress_updates"
    )

     progress = models.PositiveIntegerField(
        default=0
    )

     current_stage = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

     progress_note = models.TextField(
        blank=True,
        null=True
    )

     progress_photo = models.ImageField(
        upload_to="progress_photos/",
        blank=True,
        null=True
    )

     progress_video = models.FileField(
        upload_to="progress_videos/",
        blank=True,
        null=True
    )

     revised_completion_date = models.DateField(
        blank=True,
        null=True
    )

     delay_reason = models.TextField(
        blank=True,
        null=True
    )

     updated_at = models.DateTimeField(
        auto_now_add=True
    )

     def __str__(self):
        return f"{self.order.order_id} - {self.progress}%"

class AdminNotification(models.Model):

    NOTIFICATION_TYPES = (
        ("worker_request", "Worker Request"),
        ("worker_update", "Worker Update"),
        ("customer_request", "Customer Request"),
    )

    order = models.ForeignKey(
        customer,
        on_delete=models.CASCADE,
        related_name="admin_notifications"
    )

    worker = models.ForeignKey(
        Workers,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="admin_notifications"
    )

    notification_type = models.CharField(
        max_length=30,
        choices=NOTIFICATION_TYPES
    )

    message = models.TextField()

    progress = models.PositiveIntegerField(
        default=0
    )

    current_stage = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    revised_completion_date = models.DateField(
        blank=True,
        null=True
    )

    is_read = models.BooleanField(
        default=False
    )

    admin_response = models.TextField(
        blank=True,
        null=True
    )

    responded_at = models.DateTimeField(
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.order.order_id} - {self.notification_type}"



class Notification(models.Model):

    order = models.ForeignKey(
        "customer",
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    worker = models.ForeignKey(
        "Workers",
        on_delete=models.CASCADE,
        related_name="notifications"
    )

    message = models.TextField()

    admin_response = models.TextField(
        blank=True,
        null=True
    )

    current_stage = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    progress = models.PositiveIntegerField(
        default=0
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    responded_at = models.DateTimeField(
        blank=True,
        null=True
    )

    is_read = models.BooleanField(
        default=False
    )

    revised_completion_date = models.DateField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.worker} - {self.order}"

from django.db import models
from django.contrib.auth.models import User


class AdminSettings(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="admin"
    )

    # Profile settings
    phone = models.CharField(max_length=20, blank=True, null=True)

    # Security settings
    two_factor_auth = models.BooleanField(default=True)
    login_session_protection = models.BooleanField(default=True)

    # Notification preferences
    new_preorder_notifications = models.BooleanField(default=True)
    worker_status_updates = models.BooleanField(default=True)
    delivery_reminders = models.BooleanField(default=True)
    urgent_attention_alerts = models.BooleanField(default=True)

    # System settings
    theme = models.CharField(
        max_length=10,
        choices=[
            ("light", "Light"),
            ("dark", "Dark"),
        ],
        default="light"
    )

    date_format = models.CharField(
        max_length=20,
        default="DD-MM-YYYY"
    )

    # Access settings
    allow_worker_management = models.BooleanField(default=True)
    allow_order_management = models.BooleanField(default=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.user.username


from django.db import models
from django.contrib.auth.models import User


class AdminProfile(models.Model):

    # Link profile to a Django user
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="admin_profile"
    )

    # Personal information
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)

    # Profile image
    image = models.ImageField(
        upload_to="admin_profiles/",
        blank=True,
        null=True
    )

    # Additional information
    address = models.TextField(blank=True)
    gender = models.CharField(
        max_length=20,
        blank=True
    )
    date_of_birth = models.DateField(
        blank=True,
        null=True
    )

    # Account information
    role = models.CharField(
        max_length=50,
        default="Administrator"
    )
    is_active = models.BooleanField(default=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Admin Profile"
        verbose_name_plural = "Admin Profiles"

