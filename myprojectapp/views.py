from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.db import connection
from django.db.models import Count

from .models import customer
from .models import OrderStatus
from .models import Workers
import os




from django.shortcuts import render, redirect, get_object_or_404
from .models import *

def get_data(request):
    return HttpResponse("Working")

def home(request):
    return render(request, 'home.html')

def index(request):
    return render(request, 'index.html')


def preorder(request):
   return render(request, 'preorder.html')

from django.shortcuts import render
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from django.conf import settings

def preorderaction(request):

    cursor = connection.cursor()

    
    order_id = request.POST['order_id']
    customer_name = request.POST['customer_name']
    customer_phone = request.POST['customer_phone']
    product_code = request.POST['product_code']
    product_description = request.POST['product_description']
    fabric_type = request.POST['fabric_type']
    design_work_details = request.POST['design_work_details']
    order_received_date = request.POST['order_received_date']
    promised_delivery_date = request.POST['promised_delivery_date']
    advance_amount = request.POST['advance_amount']
    balance_amount = request.POST['balance_amount']
    customer_notes = request.POST.get('customer_notes', '')
    address = request.POST.get('address')
    reference_image = request.FILES.get("reference_image")

     
        # ==========================
        # Save Reference Image
        # ==========================
    

    image_path = None
    
    if 'reference_image' in request.FILES:
            image = request.FILES['reference_image']
    
            fs = FileSystemStorage(location=os.path.join(settings.MEDIA_ROOT, "reference_images")
)
    
            filename = fs.save(image.name, image)
    
            image_path = "reference_images/" + filename

    sql = "insert into myprojectapp_customer( order_id,customer_name,customer_phone,product_code,product_description, fabric_type,design_work_details,order_received_date,promised_delivery_date,advance_amount,balance_amount,customer_notes,address,reference_image)values('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')" % (order_id,customer_name,customer_phone,product_code,product_description, fabric_type,design_work_details,order_received_date,promised_delivery_date,advance_amount,balance_amount,customer_notes,address,image_path)
     
    cursor.execute(sql)
   
    
    # Insert into OrderStatus table
    status_sql = """
    INSERT INTO myprojectapp_orderstatus
    (
        order_id,
        status,
        remarks,
        updated_at
    )
    VALUES
    (%s,%s,%s,NOW())
    """

    cursor.execute(status_sql, (
        order_id,
        "Prebooking Received",
        "Order submitted successfully"
    ))

    msg = "<script>alert('Order Placed Successfully');window.location='/preorder/';</script>"

    return HttpResponse(msg)
   


from django.db.models import Q

def preorders(request):

    data = customer.objects.all()

    order_id = request.GET.get('order_id', '').strip()
    customer_name = request.GET.get('customer_name', '').strip()
    fabric_type = request.GET.get('fabric_type', '').strip()
    order_received_date = request.GET.get('order_received_date', '').strip()

    if order_id:
        data = data.filter(order_id__icontains=order_id)

    if customer_name:
        data = data.filter(customer_name__icontains=customer_name)

    if fabric_type:
        data = data.filter(fabric_type__icontains=fabric_type)

    if order_received_date:
        data = data.filter(order_received_date=order_received_date)

    return render(request, 'preorders.html', {'data': data})



def admin_dashboard(request):
    orders = customer.objects.all()
    total_orders = orders.count()

    context = {
        'orders': orders,
        'total_orders': total_orders,
    }

    return render(request, 'admin_dashboard.html', context)

from django.db import transaction
from django.utils import timezone

def assign_woker(request):
    worker = Workers.objects.all()

    return render(request, 'assign_worker.html', {'worker': worker})


# Assign Worker

def assign_workeraction(request):

    cursor = connection.cursor()

    na = request.POST['name']
    pe = request.POST['personal_id']
    ph = request.POST['phone']
    ad = request.POST['address']
    wo = request.POST['work_type']
    sa = request.POST['salary']
    ex = request.POST["experience"]
    jo = request.POST["joining_date"]
    ass = request.POST.get('assigned_by')
    st = request.POST.get('status')
    worker_photo = request.FILES.get('worker_photo')
    re = request.POST.get('remarks')

        
    image_path = ""

    if 'worker_photo' in request.FILES:

       image = request.FILES['worker_photo']

    fs = FileSystemStorage(
        location=os.path.join(settings.MEDIA_ROOT, "worker_photos")
    )

    filename = fs.save(image.name, image)

    image_path = "worker_photos/" + filename

    sql = "insert into myprojectapp_Workers(name,phone,address,work_type,personal_id,salary,experience,joining_date,assigned_by,status,photo,remarks) values('%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s','%s')" % (na, ph, ad, wo, pe, sa,ex,jo,ass,st,image_path,re)

    cursor.execute(sql)

    msg = "<script>alert('woker assigned Successfully');window.location='/assign_worker/';</script>"

    return HttpResponse(msg)
from django.db.models import Q

from django.db.models import Q
def worker(request):

    workers = Workers.objects.all()

    search = request.GET.get('search', '').strip()
    work_type = request.GET.get('work_type', '').strip()
    status = request.GET.get('status', '').strip()

    # Search by Name, Personal ID or Phone
    if search:
        workers = workers.filter(
            Q(name__icontains=search) |
            Q(personal_id__icontains=search) |
            Q(phone__icontains=search)
        )

    # Filter by Work Type
    if work_type:
        workers = workers.filter(work_type=work_type)

    # Filter by Status
    if status:
        workers = workers.filter(status=status)

    context = {
        "workers": workers,
        "search": search,
        "work_type": work_type,
        "status": status,
    }

    return render(request, "workers.html", context)


def workers(request):

    workers = Workers.objects.all()

    return render(request, 'workers.html', {'workers': workers})

from django.shortcuts import render, get_object_or_404
from .models import Workers, customer, assigned_Work

def workerss(request, id):

    preorder = get_object_or_404(customer, id=id)

    workers = Workers.objects.all()

    data = []

    for worker in workers:

        pending = assigned_Work.objects.filter(
            worker=worker,
            work_status='Pending'
        ).count()

        progress = assigned_Work.objects.filter(
            worker=worker,
            work_status='In Progress'
        ).count()

        data.append({
            'id': worker.id,
            'name': worker.name,
            'phone': worker.phone,
            'pending_works': pending,
            'progress_works': progress,
        })

    return render(request, 'selectworker.html', {
        'preorder': preorder,
        'data': data,
    })

from django.shortcuts import redirect

from .models import customer, Workers, assigned_Work




from django.db import connection



# SHOW SELECT WORKER PAGE

from django.shortcuts import render, get_object_or_404
from django.db.models import Count, Q

from .models import Workers, customer

from .models import Workers, assigned_Work, customer

def selectworker(request, customer_id):

    # -----------------------------------------
    # GET ORDER
    # -----------------------------------------

    order = get_object_or_404(
        customer,
        id=customer_id
    )

    # -----------------------------------------
    # CHECK IF ORDER IS ALREADY ASSIGNED
    # -----------------------------------------

    existing_assignment = assigned_Work.objects.filter(
        customer=order
    ).exclude(
        work_status="Cancelled"
    ).first()

    # -----------------------------------------
    # GET AVAILABLE WORKERS
    # -----------------------------------------

    workers = Workers.objects.filter(
        status="Available"
    ).order_by("name")

    context = {

        "customer": order,

        "workers": workers,

        "existing_assignment": existing_assignment,

        "today": timezone.now().date(),

    }

    return render(
        request,
        "selectworker.html",
        context
    )

@transaction.atomic
def selectworkeraction(request):

    if request.method != "POST":

        return redirect("preorders")


    # =========================================
    # GET FORM VALUES
    # =========================================

    customer_id = request.POST.get("customer_id")

    worker_id = request.POST.get("worker_id")

    assigned_date = request.POST.get(
        "assigned_date"
    )

    expected_completion_date = request.POST.get(
        "expected_completion_date"
    )

    priority = request.POST.get(
        "priority"
    )

    payment_status = request.POST.get(
        "payment_status",
        "Pending"
    )

    assigned_by = request.POST.get(
        "assigned_by"
    )

    remarks = request.POST.get(
        "remarks",
        ""
    )


    # =========================================
    # VALIDATE ORDER
    # =========================================

    order = get_object_or_404(
        customer,
        id=customer_id
    )


    # =========================================
    # VALIDATE WORKER
    # =========================================

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # =========================================
    # CHECK WORKER AVAILABILITY
    # =========================================

    if worker.status != "Available":

        return HttpResponse("""
            <script>
                alert("This worker is not available.");
                window.history.back();
            </script>
        """)


    # =========================================
    # CHECK IF ORDER ALREADY ASSIGNED
    # =========================================

    existing_assignment = assigned_Work.objects.filter(
        customer=order
    ).exclude(
        work_status="Cancelled"
    ).exists()


    if existing_assignment:

        return HttpResponse("""
            <script>
                alert("This order is already assigned to a worker.");
                window.location.href="/order_details/%s/";
            </script>
        """ % order.order_id)


    # =========================================
    # VALIDATE PRIORITY
    # =========================================

    if priority not in [
        "Low",
        "Medium",
        "High"
    ]:

        return HttpResponse("""
            <script>
                alert("Please select a valid priority.");
                window.history.back();
            </script>
        """)


    # =========================================
    # ASSIGNED DATE
    # =========================================

    if not assigned_date:

        assigned_date = timezone.now().date()

    else:

        from datetime import datetime

        assigned_date = datetime.strptime(
            assigned_date,
            "%Y-%m-%d"
        ).date()


    # =========================================
    # EXPECTED COMPLETION DATE
    # =========================================

    if expected_completion_date:

        from datetime import datetime

        expected_completion_date = datetime.strptime(
            expected_completion_date,
            "%Y-%m-%d"
        ).date()

    else:

        expected_completion_date = order.promised_delivery_date


    # =========================================
    # CREATE ASSIGNED WORK
    # =========================================

    assignment = assigned_Work.objects.create(

        customer=order,

        worker=worker,

        assigned_date=assigned_date,

        expected_completion_date=
            expected_completion_date,

        work_status="Assigned",

        remarks=remarks,

        priority=priority,

        assigned_by=assigned_by
            if assigned_by
            else "Admin",

        payment_status=payment_status

    )


    # =========================================
    # CHANGE WORKER STATUS
    # =========================================

    worker.status = "Busy"

    worker.save(
        update_fields=["status"]
    )


    # =========================================
    # CREATE ORDER STATUS
    # =========================================

    OrderStatus.objects.create(

        order=order,

        status="Assigned",

        remarks=(
            "Order assigned to worker "
            + worker.name
            + " ("
            + worker.personal_id
            + "). "
            + "Priority: "
            + priority
            + ". "
            + remarks
        )

    )


    # =========================================
    # SUCCESS
    # =========================================

    return HttpResponse("""
        <script>
            alert("Worker assigned successfully.");
            window.location.href="/order_details/%s/";
        </script>
    """ % order.order_id)


def loginaction(request):

    if request.method == 'POST':

        personal_id = request.POST['personal_id']

        name = request.POST.get('x_user_784')

        # ADMIN LOGIN

        if name == "admin@gmail.com" and personal_id == "admin":

            request.session['admin'] = True

            return redirect('/admin_dashboard/')

        # WORKER LOGIN

        cursor = connection.cursor()

        sql = """
        SELECT *
        FROM myprojectapp_workers
        WHERE personal_id = %s
        AND name = %s
        """

        cursor.execute(sql, [personal_id, name])

        worker = cursor.fetchone()

        if worker:

            request.session['worker_id'] = worker[0]

            return redirect('/worker_dashboard/')

        else:

            return render(
                request,
                'home.html',
                {
                    'error': 'Invalid Username or Personal ID'
                }
            )

    return render(request, 'home.html')
from django.shortcuts import render, get_object_or_404
from .models import Workers, assigned_Work



def worker_dashboard(request):

    # =====================================================
    # GET LOGGED-IN WORKER ID FROM SESSION
    # =====================================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return render(request, "worker_login.html")


    # =====================================================
    # GET LOGGED-IN WORKER
    # =====================================================

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # =====================================================
    # TOTAL ORDERS ASSIGNED TO THIS WORKER
    # =====================================================

    total_orders = assigned_Work.objects.filter(
        worker=worker
    ).exclude(
        work_status="Cancelled"
    ).count()


    # =====================================================
    # PENDING ORDERS
    # Orders waiting for worker acceptance
    # =====================================================

    pending_orders = assigned_Work.objects.filter(
    worker=worker,
    work_status__in=[
        "Accepted by Worker",
        "Work Started",
        "In Progress",
        "Quality Checking",
        "Work Completed",
        "Ready for Delivery",
        ]
     ).count()

    # =====================================================
    # IN PROGRESS
    # Orders accepted by worker
    # =====================================================

    in_progress_orders = assigned_Work.objects.filter(
        worker=worker,
        work_status="In Progress"
    ).count()


    # =====================================================
    # COMPLETED ORDERS
    # =====================================================

    completed_orders = assigned_Work.objects.filter(
        worker=worker,
        work_status__in=[
            "Work Completed",
            "Ready for Delivery",
            "Delivered"
        ]
    ).count()


    # =====================================================
    # CURRENT WORK
    # Only accepted work is considered current work
    # =====================================================

    current_work = assigned_Work.objects.filter(
        worker=worker,
        work_status="Accepted by Worker"
    ).select_related(
        "customer",
        "worker"
    ).order_by(
        "-assigned_date"
    ).first()


    # =====================================================
    # WORK REQUIRING ACTION
    # Orders waiting for worker acceptance
    # =====================================================

    action_orders = assigned_Work.objects.filter(
        worker=worker,
        work_status="Assigned"
    ).select_related(
        "customer",
        "worker"
    ).order_by(
        "expected_completion_date"
    )


    # =====================================================
    # UPCOMING DEADLINES
    # =====================================================

    upcoming_deadlines = assigned_Work.objects.filter(
        worker=worker
    ).exclude(
        work_status__in=[
            "Work Completed",
            "Ready for Delivery",
            "Delivered",
            "Cancelled"
        ]
    ).select_related(
        "customer"
    ).order_by(
        "expected_completion_date"
    )[:5]


    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        # Worker information
        "worker": worker,

        # Statistics
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "in_progress_orders": in_progress_orders,
        "completed_orders": completed_orders,

        # Work
        "current_work": current_work,
        "action_orders": action_orders,
        "upcoming_deadlines": upcoming_deadlines,
    }


    return render(
        request,
        "worker_dashboard.html",
        context
    )
def neworders(request, id):

    work = get_object_or_404(
        assigned_Work.objects.select_related(
            'customer',
            'worker'
        ),
        id=id
    )

    # Get the latest order status
    latest_status = OrderStatus.objects.filter(
        order=work.customer
    ).order_by('-updated_at').first()

    context = {
        'work': work,
        'order': work.customer,
        'worker': work.worker,
        'latest_status': latest_status,
    }

    return render(
        request,
        'neworders.html',
        context
    )

    

from django.shortcuts import redirect, get_object_or_404

def accept_order(request, id):

    work = get_object_or_404(assigned_Work, id=id)

    work.work_status = 'In Progress'

    work.save()

    return redirect('/worker_dashboard/')

def completed_orders(request, id):

    work = assigned_Work.objects.get(id=id)

    work.work_status = 'Completed'

    work.save()

    return redirect('/worker_dashboard/')

def completedorders(request):

    worker_id = request.session.get('worker_id')

    data = assigned_Work.objects.filter(
        worker_id=worker_id,
        work_status='Completed'
    )

    return render(
        request,
        'completedorders.html',
        {
            'data': data
        }
    )


def trackorder(request):

    # =====================================================
    # GET ALL ASSIGNED ORDERS
    # =====================================================

    orders = assigned_Work.objects.select_related(
        "customer",
        "worker"
    ).all().order_by("-assigned_date")


    # =====================================================
    # SEARCH
    # =====================================================

    search = request.GET.get("search", "").strip()

    if search:

        orders = orders.filter(

            Q(customer__order_id__icontains=search) |
            Q(customer__customer_name__icontains=search) |
            Q(customer__product_code__icontains=search) |
            Q(worker__name__icontains=search) |
            Q(worker__personal_id__icontains=search)

        )


    # =====================================================
    # STATUS FILTER
    # =====================================================

    status = request.GET.get("status", "").strip()

    if status:

        orders = orders.filter(
            work_status=status
        )


    # =====================================================
    # PRIORITY FILTER
    # =====================================================

    priority = request.GET.get("priority", "").strip()

    if priority:

        orders = orders.filter(
            priority=priority
        )


    # =====================================================
    # STATISTICS
    # =====================================================

    # Total assigned orders
    total_orders = assigned_Work.objects.exclude(
        work_status="Cancelled"
    ).count()


    # Active orders
    active_orders = assigned_Work.objects.filter(

        work_status__in=[
            "Assigned",
            "Fabric Send",
            "Accepted by Worker",
            "Fabric Collected",
            "Work Started",
            "In Progress",
            "Quality Checking",
            "On Hold",
            "Returned for Rework",
        ]

    ).count()


    # Completed orders
    completed_orders = assigned_Work.objects.filter(

        work_status__in=[
            "Work Completed",
            "Ready for Delivery",
            "Delivered",
        ]

    ).count()


    # Pending orders
    pending_orders = assigned_Work.objects.filter(

        work_status__in=[
            "Assigned",
            "Accepted by Worker",
            "Fabric Collected",
        ]

    ).count()


    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "orders": orders,

        "total_orders": total_orders,

        "active_orders": active_orders,

        "completed_orders": completed_orders,

        "pending_orders": pending_orders,

        "search": search,

        "status": status,

        "priority": priority,

    }


    # =====================================================
    # RENDER
    # =====================================================

    return render(
        request,
        "trackorder.html",
        context
    )

def worker_order(request, worker_id):

    worker = get_object_or_404(Workers, id=worker_id)

    orders = assigned_Work.objects.filter(
        worker=worker
    )

    return render(
        request,
        'worker_order.html',
        {
            'worker': worker,
            'orders': orders
        }
    )

def current_order(request, id):

    worker = get_object_or_404(Workers, id=id)

    orders = assigned_Work.objects.filter(
        worker=worker,
        work_status='In Progress'
    )

    return render(
        request,
        'current_order.html',
        {
            'worker': worker,
            'orders': orders
        }
    )


def completed_order(request, id):

    worker = get_object_or_404(Workers, id=id)

    orders = assigned_Work.objects.filter(
        worker=worker,
        work_status='Completed'
    )

    return render(
        request,
        'completed_order.html',
        {
            'worker': worker,
            'orders': orders
        }
    )


def completed_ordert(request, id):

    work = assigned_Work.objects.get(id=id)

    work.work_status = 'Completed'

    work.save()

    return redirect('/completedorders/')

def editworker(request, id):

    worker = Workers.objects.get(id=id)
    return render(request, 'editworker.html', {'worker': worker})

from django.shortcuts import render, get_object_or_404

def edit_order(request, id):
    Customer = get_object_or_404(customer, id=id)
    return render(request, 'edit_order.html', {'Customer': Customer})

from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages


def update_order(request, id):
    Customer = get_object_or_404(customer, id=id)

    if request.method == "POST":
        Customer.order_id = request.POST.get('order_id')
        Customer.customer_name = request.POST.get('customer_name')
        Customer.customer_phone = request.POST.get('customer_phone')
        Customer.product_code = request.POST.get('product_code')
        Customer.product_description = request.POST.get('product_description')
        Customer.fabric_type = request.POST.get('fabric_type')
        Customer.design_work_details = request.POST.get('design_work_details')
        Customer.order_received_date = request.POST.get('order_received_date')
        Customer.promised_delivery_date = request.POST.get('promised_delivery_date')
        Customer.advance_amount = request.POST.get('advance_amount')
        Customer.balance_amount = request.POST.get('balance_amount')
        Customer.customer_notes = request.POST.get('customer_notes')
        Customer.address = request.POST.get('address')

        if request.FILES.get('reference_image'):
            Customer.reference_image = request.FILES['reference_image']

        Customer.save()

        msg = f"""
        <script>
            alert('Order updated successfully!');
            window.location='/preorders/';
        </script>
        """

        return HttpResponse(msg)

    return redirect('edit_order', id=id)

def delete_order(request, id):
    customer.objects.get(id=id).delete()
    return redirect('/preorders/')

def update_worker(request, id):
    worker = Workers.objects.get(id=id)

    worker.name = request.POST['name']
    worker.phone = request.POST['phone']
    worker.address = request.POST['address']
    worker.work_type = request.POST['work_type']
    worker.personal_id = request.POST['personal_id']
    worker.salary = request.POST['salary']

    worker.save()

    return redirect('/workers/')

def delete_worker(request, id):
    Workers.objects.get(id=id).delete()
    return redirect('/workers/')

def order_details(request, order_id):

    # Customer details
    order = customer.objects.get(order_id=order_id)

    current_status = OrderStatus.objects.filter(
        order=order
    ).order_by('-updated_at').first()

    timeline = OrderStatus.objects.filter(
        order=order
    ).order_by('updated_at')

      # assigned Worker
    #assignment = assigned_Work.objects.filter(
        #preorder=order
   # ).select_related('worker').first()
    #worker = assignment.worker if assignment else None


    context = {
        "order": order,
        "current_status": current_status,
        "timeline": timeline,
        #"assignment":assignment
    }

    return render(request, "order_details.html", context)

from django.shortcuts import render, get_object_or_404
from .models import Workers, assigned_Work

def worker_details(request, worker_id):

    # Worker Details
    worker = get_object_or_404(Workers, id=worker_id)

    # Orders assigned to this worker
    assigned_orders = assigned_Work.objects.filter(
        worker=worker
    ).select_related('customer')

    # Statistics
    total_orders = assigned_orders.count()

    completed_orders = assigned_orders.filter(
        work_status="Delivered"
    ).count()

    in_progress_orders = assigned_orders.exclude(
        work_status="Delivered"
    ).count()

    pending_orders = assigned_orders.filter(
        work_status="Assigned"
    ).count()

    context = {
        "worker": worker,
        "assigned_orders": assigned_orders,
        "total_orders": total_orders,
        "completed_orders": completed_orders,
        "in_progress_orders": in_progress_orders,
        "pending_orders": pending_orders,
    }

    return render(request, "worker_details.html", context)
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import assigned_Work


def assign_fabric(request):

    if request.method == "POST":

        order_id = request.POST.get("order_id")
        customer_name = request.POST.get("customer_name")
        fabric_type = request.POST.get("fabric_type")
        quantity = request.POST.get("quantity")
        worker_name = request.POST.get("worker_name")
        assigned_date = request.POST.get("assigned_date")
        completion_date = request.POST.get("completion_date")
        instructions = request.POST.get("instructions")


        # Save assignment

        assigned_Work.objects.create(

            order_id=order_id,

            customer_name=customer_name,

            fabric_type=fabric_type,

            quantity=quantity,

            worker_name=worker_name,

            assigned_date=assigned_date,

            completion_date=completion_date,

            instructions=instructions,

            work_status="Assigned"

        )


        messages.success(
            request,
            "Fabric assigned successfully!"
        )

        return redirect("/assign_fabric/")


    # Display existing assignments

    assigned_fabrics = assigned_Work.objects.all().order_by("-id")


    return render(
        request,
        "assign_fabric.html",
        {
            "assigned_fabrics": assigned_fabrics
        }
    )
def assignfabric(request):

    assignments = assigned_Work.objects.filter(
        work_status="Assigned"
    ).select_related(
        "customer",
        "worker"
    ).order_by(
        "-assigned_date"
    )

    context = {
        "assignments": assignments,
    }

    return render(
        request,
        "assignfabric.html",
        context
    )



# ============================================================
# ASSIGN FABRIC - SHOW FORM / SAVE FABRIC
# ============================================================

@transaction.atomic
def assign_fabric_form(request, id):

    # --------------------------------------------------------
    # GET ASSIGNMENT
    # --------------------------------------------------------

    assignment = get_object_or_404(
        assigned_Work.objects.select_related(
            'customer',
            'worker'
        ),
        id=id
    )

    order = assignment.customer
    worker = assignment.worker

    # --------------------------------------------------------
    # DO NOT ALLOW FABRIC TO BE SENT AGAIN
    # --------------------------------------------------------

    if assignment.work_status != 'Assigned':

        return HttpResponse("""
            <script>
                alert("Fabric has already been sent for this order.");
                window.location.href="/assignfabric/";
            </script>
        """)

    # ========================================================
    # POST
    # ========================================================

    if request.method == 'POST':

        # ----------------------------------------------------
        # GET FORM VALUES
        # ----------------------------------------------------

        work_type = request.POST.get(
            'work_type',
            ''
        ).strip()

        fabric_quantity = request.POST.get(
            'fabric_quantity'
        )

        fabric_details = request.POST.get(
            'fabric_details',
            ''
        ).strip()

        fabric_sent_date = request.POST.get(
            'fabric_sent_date'
        )

        special_instructions = request.POST.get(
            'special_instructions',
            ''
        ).strip()

        reference_image = request.FILES.get(
            'work_reference_image'
        )

        # ----------------------------------------------------
        # VALIDATE WORK TYPE
        # ----------------------------------------------------

        if not work_type:

            return HttpResponse("""
                <script>
                    alert("Please select the work type.");
                    window.history.back();
                </script>
            """)

        # ----------------------------------------------------
        # VALIDATE QUANTITY
        # ----------------------------------------------------

        if not fabric_quantity:

            return HttpResponse("""
                <script>
                    alert("Please enter the fabric quantity.");
                    window.history.back();
                </script>
            """)

        # ----------------------------------------------------
        # FABRIC SENT DATE
        # ----------------------------------------------------

        if not fabric_sent_date:

            fabric_sent_date = timezone.now().date()

        # ====================================================
        # SAVE FABRIC DETAILS TO assigned_Work
        # ====================================================

        assignment.work_type = work_type

        assignment.fabric_quantity = fabric_quantity

        assignment.fabric_details = fabric_details

        assignment.fabric_sent_date = fabric_sent_date

        assignment.special_instructions = special_instructions

        # ----------------------------------------------------
        # SAVE REFERENCE IMAGE
        # ----------------------------------------------------

        if reference_image:

            assignment.work_reference_image = reference_image

        elif order.reference_image:

            # Use preorder reference image
            # if admin did not upload another image

            assignment.work_reference_image = (
                order.reference_image
            )

        # ====================================================
        # CHANGE assigned_Work STATUS
        # ====================================================

        assignment.work_status = "Fabric Sent"

        assignment.save()

        # ====================================================
        # CREATE ORDER STATUS HISTORY
        # ====================================================

        OrderStatus.objects.create(

            order=order,

            status="Fabric Sent to Worker",

            remarks=(
                "Fabric sent to worker "
                + worker.name
                + " for "
                + work_type
                + ". "
                + "Quantity: "
                + str(fabric_quantity)
                + " meters. "
                + (
                    "Fabric details: "
                    + fabric_details
                    if fabric_details
                    else ""
                )
                + (
                    " Special instructions: "
                    + special_instructions
                    if special_instructions
                    else ""
                )
            )

        )

        # ====================================================
        # SUCCESS
        # ====================================================

        return HttpResponse("""
            <script>
                alert("Fabric sent to worker successfully.");
                window.location.href="/assignfabric/";
            </script>
        """)

    # ========================================================
    # GET - SHOW FORM
    # ========================================================

    context = {

        'assignment': assignment,

        'order': order,

        'worker': worker,

        'today': timezone.now().date(),

    }

    return render(
        request,
        'assign_fabric_form.html',
        context
    )

def calender(request):

    return render(request,"calender.html")

def my_orderss(request):

    # Get logged-in worker ID from session
    worker_id = request.session.get('worker_id')

    # If worker is not logged in
    if not worker_id:
        return redirect('/login/')

    # Get worker
    worker = get_object_or_404(
        Workers,
        id=worker_id
    )

    # Get only orders assigned to this worker
    assigned_works = assigned_Work.objects.filter(
        worker=worker
    ).select_related(
        'customer',
        'worker'
    ).order_by('-assigned_date')

    context = {
        'worker': worker,
        'assigned_works': assigned_works,
    }

    return render(
        request,
        'my_orderss.html',
        context
    )

def accept_order(request, id):

    if request.method == 'POST':

        # Get the assigned work
        work = get_object_or_404(
            assigned_Work,
            id=id
        )

        # Change Assigned_Work status
        work.work_status = 'Accepted by Worker'
        work.save()

        # Get the customer's order
        order = work.customer

        # Update the latest OrderStatus
        order_status = OrderStatus.objects.filter(
            order=order
        ).order_by('-updated_at').first()

        if order_status:

            order_status.status = 'Worker Accepted'
            order_status.save()

        else:

            # If no status exists, create one
            OrderStatus.objects.create(
                order=order,
                status='Worker Accepted'
            )

    return redirect('my_orderss')


def accept_order(request, id):

    if request.method == "POST":

        # Get the assigned work
        work = get_object_or_404(
            assigned_Work,
            id=id
        )

        # Change assigned work status
        work.work_status = "Accepted by Worker"
        work.save()

        # Change the customer order status
        order_status = OrderStatus.objects.filter(
            order=work.customer
        ).order_by("-updated_at").first()

        if order_status:
            order_status.status = "Worker Accepted"
            order_status.save()

        else:
            # If no OrderStatus exists, create one
            OrderStatus.objects.create(
                order=work.customer,
                status="Worker Accepted"
            )

        messages.success(
            request,
            f"Order {work.customer.order_id} accepted successfully."
        )

        return redirect("my_orderss")

    return redirect("my_orderss")
def pendingw(request):

    # Get logged-in worker
    worker_id = request.session.get("worker_id")

    # If worker is not logged in
    if not worker_id:
        return render(request, "worker_login.html")

    # Get worker
    worker = get_object_or_404(
        Workers,
        id=worker_id
    )

    # -----------------------------------------
    # PENDING / ACTIVE WORK STATUSES
    # -----------------------------------------

    pending_statuses = [
        "Accepted by Worker",
        "Work Started",
        "In Progress",
        "Quality Checking",
        "Work Completed",
        "Ready for Delivery",
    ]

    # -----------------------------------------
    # GET PENDING ORDERS FOR THIS WORKER
    # -----------------------------------------

    pending_orders = assigned_Work.objects.filter(
        worker=worker,
        work_status__in=pending_statuses
    ).select_related(
        "worker",
        "customer"
    ).order_by(
        "-assigned_date"
    )

    # -----------------------------------------
    # CONTEXT
    # -----------------------------------------

    context = {
        "worker": worker,
        "pending_orders": pending_orders,
    }

    return render(
        request,
        "pendingw.html",
        context
    )