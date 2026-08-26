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
        max_length=20,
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
        ('Low','Low'),
        ('Medium','Medium'),
        ('High','High')
    ),
    default='Medium'
   )

    assigned_by = models.CharField(max_length=100)

    payment_status = models.CharField(
    max_length=20,
    choices=(
        ('Pending','Pending'),
        ('Paid','Paid'),
    ),
    default='Pending'

    
)

   # =================================
    # FABRIC / WORK DETAILS
    # =================================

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