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

    # Count preorders/work currently in progress
    in_progress_orders = assigned_Work.objects.filter(
        work_status='Work In Progress'
    ).count()

    context = {
        'orders': orders,
        'total_orders': total_orders,
        'in_progress_orders': in_progress_orders,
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
    # GET LOGGED-IN WORKER
    # =====================================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return render(
            request,
            "worker_login.html"
        )

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )

    # =====================================================
    # TOTAL ASSIGNED ORDERS
    # =====================================================

    total_orders = assigned_Work.objects.filter(
        worker=worker
    ).exclude(
        work_status="Cancelled"
        
    ).count()

    # =====================================================
    # PENDING ORDERS
    # =====================================================

    pending_orders = assigned_Work.objects.filter(
        worker=worker,
         work_status__in=[
                    "Accepted by Worker","Assigned" ]
    ).count()

    # =====================================================
    # IN PROGRESS
    # =====================================================

    in_progress_orders = assigned_Work.objects.filter(
        worker=worker,
        work_status__in=[
           
            "Work Started",
            "Work In Progress",
            "In Progress"
        ]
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
    # =====================================================

    current_work = assigned_Work.objects.filter(
        worker=worker,
        work_status__in=[
            
            "Work Started",
            "Work In Progress",
            "In Progress"
        ]
    ).select_related(
        "customer",
        "worker"
    ).order_by(
        "-assigned_date"
    ).first()

    # =====================================================
    # DEFAULT CURRENT PROGRESS VALUES
    # =====================================================

    current_progress = 0
    current_stage = "Work In Progress"
    current_due_date = None

    # =====================================================
    # GET LATEST PROGRESS UPDATE
    # =====================================================

    if current_work:

        latest_progress = WorkerProgressDetails.objects.filter(
            assigned_work=current_work
        ).order_by(
            "-updated_at"
        ).first()

        if latest_progress:

            current_progress = latest_progress.progress

            current_stage = (
                latest_progress.current_stage
                or "Work In Progress"
            )

            # Revised date has priority
            if latest_progress.revised_completion_date:

                current_due_date = (
                    latest_progress.revised_completion_date
                )

    # =====================================================
    # IF NO REVISED DATE, USE ASSIGNED WORK DATE
    # =====================================================

    if current_work and not current_due_date:

        current_due_date = (
            current_work.expected_completion_date
        )

    # =====================================================
    # WORK REQUIRING ACTION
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
        "customer",
        "worker"
    ).order_by(
        "expected_completion_date"
    )[:5]

    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "worker": worker,

        # Statistics
        "total_orders": total_orders,
        "pending_orders": pending_orders,
        "in_progress_orders": in_progress_orders,
        "completed_orders": completed_orders,

        # Current Work
        "current_work": current_work,

        # Latest Progress
        "current_progress": current_progress,
        "current_stage": current_stage,
        "current_due_date": current_due_date,

        # Action Orders
        "action_orders": action_orders,

        # Upcoming Deadlines
        "upcoming_deadlines": upcoming_deadlines,
    }

    # =====================================================
    # RENDER
    # =====================================================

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

#def accept_order(request, id):

   # work = get_object_or_404(assigned_Work, id=id)

    #work.work_status = 'In Progress'

    #work.save()

   # return redirect('/worker_dashboard/')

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

    order = customer.objects.get(order_id=order_id)

    current_status = OrderStatus.objects.filter(
        order=order
    ).order_by('-updated_at').first()

    timeline = OrderStatus.objects.filter(
        order=order
    ).order_by('updated_at')

    assignment = assigned_Work.objects.filter(
        customer=order
    ).select_related('worker').first()

    worker = assignment.worker if assignment else None

    # Status progression
    status_steps = {
        "Prebooking Received": 0,
        "Assigned": 1,
        "Accepted": 2,
        "Work Started": 3,
        "Quality Check": 4,
        "Ready": 5,
        "Delivered": 6,
    }

    current_step = 0

    if current_status:
        current_step = status_steps.get(
            current_status.status,
            0
        )

    context = {
        "order": order,
        "current_status": current_status,
        "timeline": timeline,
        "assignment": assignment,
        "worker": worker,
        "current_step": current_step,
    }

    return render(request, "order_details.html", context)

from django.db.models import Q, OuterRef, Subquery


from django.shortcuts import render
from django.db.models import Q


def trackorder(request):

    # =====================================================
    # GET ASSIGNED ORDERS
    # =====================================================

    orders = list(
        assigned_Work.objects.select_related(
            "customer",
            "worker"
        ).all().order_by("-assigned_date")
    )


    # =====================================================
    # GET LATEST ORDER STATUS
    # =====================================================

    for item in orders:

        # Get the order ID from customer
        order_id = item.customer.order_id

        # IMPORTANT:
        # OrderStatus.order is storing the order ID
        latest_status = (
            OrderStatus.objects
            .filter(order=str(order_id))
            .order_by("-updated_at")
            .first()
        )

        if latest_status:

            item.latest_order_status = latest_status.status
            item.latest_status_date = latest_status.updated_at

        else:

            # If no OrderStatus exists,
            # use assigned_Work status as fallback
            item.latest_order_status = item.work_status
            item.latest_status_date = item.assigned_date


        # =================================================
        # PROGRESS STEP
        # =================================================

        status = item.latest_order_status

        status_steps = {

            "Assigned": 1,

            "Accepted": 2,
            "Accepted by Worker": 2,

            "Fabric Send": 2,
            "Fabric Collected": 2,

            "Work Started": 3,
            "In Progress": 3,
            "Work In Progress": 3,

            "Quality Check": 4,
            "Quality Checking": 4,

            "Ready": 5,
            "Ready for Delivery": 5,

            "Delivered": 6,

            "Work Completed": 5,

            "On Hold": 3,
            "Returned for Rework": 3,

            "Cancelled": 0,
        }

        item.progress_step = status_steps.get(status, 1)


    # =====================================================
    # SEARCH
    # =====================================================

    search = request.GET.get("search", "").strip()

    if search:

        orders = [
            item for item in orders
            if (
                search.lower() in str(item.customer.order_id).lower()
                or search.lower() in str(item.customer.customer_name).lower()
                or search.lower() in str(item.customer.product_code).lower()
                or search.lower() in str(item.worker.name).lower()
                or search.lower() in str(item.worker.personal_id).lower()
            )
        ]


    # =====================================================
    # STATUS FILTER
    # =====================================================

    status = request.GET.get("status", "").strip()

    if status:

        orders = [
            item for item in orders
            if item.latest_order_status == status
        ]


    # =====================================================
    # PRIORITY FILTER
    # =====================================================

    priority = request.GET.get("priority", "").strip()

    if priority:

        orders = [
            item for item in orders
            if item.priority == priority
        ]


    # =====================================================
    # STATISTICS
    # =====================================================

    total_orders = len(orders)


    active_statuses = [
        "Assigned",
        "Accepted",
        "Accepted by Worker",
        "Fabric Send",
        "Fabric Collected",
        "Work Started",
        "In Progress",
        "Work In Progress",
        "Quality Check",
        "Quality Checking",
        "On Hold",
        "Returned for Rework",
    ]


    completed_statuses = [
        "Work Completed",
        "Ready",
        "Ready for Delivery",
        "Delivered",
    ]


    pending_statuses = [
        "Assigned",
        "Accepted",
        "Accepted by Worker",
        "Fabric Collected",
    ]


    active_orders = sum(
        1 for item in orders
        if item.latest_order_status in active_statuses
    )


    completed_orders = sum(
        1 for item in orders
        if item.latest_order_status in completed_statuses
    )


    pending_orders = sum(
        1 for item in orders
        if item.latest_order_status in pending_statuses
    )


    high_priority_orders = sum(
        1 for item in orders
        if item.priority == "High"
    )


    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "orders": orders,

        "total_orders": total_orders,

        "active_orders": active_orders,

        "completed_orders": completed_orders,

        "pending_orders": pending_orders,

        "high_priority_orders": high_priority_orders,

        "search": search,

        "status": status,

        "priority": priority,
    }


    return render(
        request,
        "trackorder.html",
        context
    )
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
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

# Make sure these are imported from your models
from .models import Workers, assigned_Work, OrderStatus


def my_orderss(request):

    # =====================================================
    # GET LOGGED-IN WORKER ID
    # =====================================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # =====================================================
    # GET LOGGED-IN WORKER
    # =====================================================

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # =====================================================
    # SHOW ONLY NEWLY ASSIGNED PREORDERS
    # =====================================================

    assigned_works = assigned_Work.objects.filter(
        worker=worker,
        work_status__in=["Assigned", "Fabric Sent"]
    ).select_related(
        "customer",
        "worker"
    ).order_by(
        "-assigned_date"
    )


    # =====================================================
    # CONTEXT
    # =====================================================

    context = {
        "worker": worker,
        "assigned_works": assigned_works,
    }


    return render(
        request,
        "my_orderss.html",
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




def pendingw(request):

    # -----------------------------------------
    # GET LOGGED-IN WORKER
    # -----------------------------------------

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return render(request, "worker_login.html")


    # -----------------------------------------
    # GET WORKER
    # -----------------------------------------

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # -----------------------------------------
    # PENDING WORK
    #
    # Only show orders where:
    # Worker accepted the order
    # BUT work has not started yet
    # -----------------------------------------

    pending_orders = assigned_Work.objects.filter(
        worker=worker,
        work_status="Accepted by Worker"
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


def confirm_fabric_received(request, id):

    work = get_object_or_404(
        assigned_Work,
        id=id
    )

    # Only accepted orders can confirm fabric received
    if work.work_status != "Accepted by Worker":

        messages.warning(
            request,
            "This order is not ready for fabric confirmation."
        )

        return redirect("pendingw")

    # -------------------------------------------------
    # UPDATE ORDERSTATUS ONLY
    # -------------------------------------------------

    order_status = OrderStatus.objects.filter(
        order=work.customer
    ).order_by("-updated_at").first()

    if order_status:

        order_status.status = "Fabric Received"

        order_status.remarks = (
            "Fabric received by worker."
        )

        order_status.save()

    else:

        OrderStatus.objects.create(
            order=work.customer,
            status="Fabric Received",
            remarks="Fabric received by worker."
        )

    messages.success(
        request,
        "Fabric received successfully."
    )

    # Open Start Work page
    return redirect(
        "start_work",
        id=work.id
    )

from django.shortcuts import get_object_or_404, render, redirect
from django.contrib import messages

from .models import (
    assigned_Work,
    OrderStatus,
    WorkStartDetails
)


def start_work(request, id):

    # =====================================================
    # GET THE ASSIGNED WORK
    # =====================================================

    work = get_object_or_404(
        assigned_Work,
        id=id
    )

    worker = work.worker

    # =====================================================
    # GET REQUEST
    # =====================================================

    if request.method == "GET":

        # Check latest OrderStatus
        order_status = OrderStatus.objects.filter(
            order=work.customer
        ).order_by("-updated_at").first()

        # Worker can start only after fabric is received
        if not order_status or order_status.status != "Fabric Received":

            messages.warning(
                request,
                "Fabric must be received before starting work."
            )

            return redirect("pendingw")

        context = {
            "work": work,
            "worker": worker,
        }

        return render(
            request,
            "start_work.html",
            context
        )

    # =====================================================
    # POST REQUEST
    # =====================================================

    if request.method == "POST":

        start_date = request.POST.get("start_date")
        start_time = request.POST.get("start_time")

        estimated_date = request.POST.get("estimated_date")
        estimated_time = request.POST.get("estimated_time")

        # =================================================
        # VALIDATION
        # =================================================

        if not start_date or not start_time:

            messages.error(
                request,
                "Please enter the work start date and time."
            )

            return render(
                request,
                "start_work.html",
                {
                    "work": work,
                    "worker": worker,
                }
            )

        if not estimated_date or not estimated_time:

            messages.error(
                request,
                "Please enter the estimated finishing date and time."
            )

            return render(
                request,
                "start_work.html",
                {
                    "work": work,
                    "worker": worker,
                }
            )

        # =================================================
        # 1. SAVE WORK START DETAILS
        # =================================================

        WorkStartDetails.objects.update_or_create(

            assigned_work=work,

            defaults={

                "order": work.customer,

                "worker": worker,

                "worker_name": worker.name,

                "work_started_date": start_date,

                "work_started_time": start_time,

                "estimated_finishing_date": estimated_date,

                "estimated_finishing_time": estimated_time,

            }
        )

        # =================================================
        # 2. UPDATE ASSIGNED WORK STATUS
        # =================================================

        work.work_status = "Work Started"

        work.save()

        # =================================================
        # 3. UPDATE ORDER STATUS
        # =================================================

        order_status = OrderStatus.objects.filter(
            order=work.customer
        ).order_by("-updated_at").first()

        if order_status:

            order_status.status = "Work Started"

            order_status.remarks = (
                f"Work started by {worker.name}. "
                f"Start: {start_date} {start_time}. "
                f"Estimated completion: "
                f"{estimated_date} {estimated_time}."
            )

            order_status.save()

        else:

            OrderStatus.objects.create(

                order=work.customer,

                status="Work Started",

                remarks=(
                    f"Work started by {worker.name}. "
                    f"Start: {start_date} {start_time}. "
                    f"Estimated completion: "
                    f"{estimated_date} {estimated_time}."
                )
            )

        # =================================================
        # SUCCESS MESSAGE
        # =================================================

        messages.success(
            request,
            "Work started successfully."
        )

        return redirect(
            "worker_dashboard"
        )

    return redirect("pendingw")

from django.shortcuts import render, redirect, get_object_or_404

from .models import (
    Workers,
    assigned_Work,
    WorkStartDetails,
    WorkerProgressDetails,
    
)


def work_in_progress(request, id):

    # =====================================================
    # GET LOGGED-IN WORKER
    # =====================================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # =====================================================
    # GET WORKER
    # =====================================================

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # =====================================================
    # GET ASSIGNED WORK
    # =====================================================

    work = get_object_or_404(
        assigned_Work.objects.select_related(
            "customer",
            "worker"
        ),
        id=id,
        worker=worker
    )


    # =====================================================
    # START WORK DETAILS
    # =====================================================

    start_details = (
        WorkStartDetails.objects
        .filter(
            order=work.customer,
            worker=worker
        )
        .order_by("-id")
        .first()
    )


    # =====================================================
    # PROGRESS UPDATES
    # =====================================================

    progress_updates = (
        WorkerProgressDetails.objects
        .filter(
            assigned_work=work
        )
        .select_related(
            "worker",
            "order"
        )
        .order_by(
            "-updated_at"
        )
    )


    # =====================================================
    # LATEST PROGRESS UPDATE
    # =====================================================

    latest_progress = progress_updates.first()


   

    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "worker": worker,

        "work": work,

        "start_details": start_details,

        "progress_updates": progress_updates,

        "latest_progress": latest_progress,

        
    }


    # =====================================================
    # RENDER
    # =====================================================

    return render(
        request,
        "work_in_progress.html",
        context
    )

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db import transaction

from .models import (
    Workers,
    assigned_Work,
    OrderStatus,
    WorkerProgressDetails
)


def update_progress(request, id):

    # =====================================================
    # GET LOGGED-IN WORKER
    # =====================================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # =====================================================
    # GET WORKER
    # =====================================================

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # =====================================================
    # GET ASSIGNED WORK
    # =====================================================

    work = get_object_or_404(
        assigned_Work.objects.select_related(
            "customer",
            "worker"
        ),
        id=id,
        worker=worker
    )


    # =====================================================
    # CHECK WORK STATUS
    # =====================================================

    if work.work_status not in [
        "Work Started",
        "In Progress"
    ]:

        messages.warning(
            request,
            "This work cannot be updated."
        )

        return redirect("worker_dashboard")


    # =====================================================
    # CURRENT ORDER STATUS
    # =====================================================

    current_order_status = (
        OrderStatus.objects
        .filter(
            order=work.customer
        )
        .order_by(
            "-updated_at"
        )
        .first()
    )


    # =====================================================
    # PROGRESS HISTORY
    # =====================================================

    progress_history = (
        WorkerProgressDetails.objects
        .filter(
            assigned_work=work
        )
        .select_related(
            "worker",
            "order"
        )
        .order_by(
            "-updated_at"
        )
    )


    # =====================================================
    # LATEST PROGRESS
    # =====================================================

    latest_progress = progress_history.first()


    # =====================================================
    # POST
    # =====================================================

    if request.method == "POST":

        progress_percentage = request.POST.get(
            "progress_percentage"
        )

        current_stage = request.POST.get(
            "current_stage"
        )

        progress_note = request.POST.get(
            "progress_note",
            ""
        ).strip()

        revised_completion_date = request.POST.get(
            "revised_completion_date"
        )

        delay_reason = request.POST.get(
            "delay_reason",
            ""
        ).strip()

        progress_photo = request.FILES.get(
            "progress_photo"
        )

        progress_video = request.FILES.get(
            "progress_video"
        )


        # =================================================
        # VALIDATE PROGRESS
        # =================================================

        if not progress_percentage:

            messages.error(
                request,
                "Please enter progress percentage."
            )

            return redirect(
                "update_progress",
                id=work.id
            )


        try:

            progress_percentage = int(
                progress_percentage
            )

        except (ValueError, TypeError):

            messages.error(
                request,
                "Invalid progress percentage."
            )

            return redirect(
                "update_progress",
                id=work.id
            )


        if not 0 <= progress_percentage <= 100:

            messages.error(
                request,
                "Progress must be between 0 and 100."
            )

            return redirect(
                "update_progress",
                id=work.id
            )


        # =================================================
        # SAVE
        # =================================================

        with transaction.atomic():

            # ---------------------------------------------
            # CREATE PROGRESS UPDATE
            # ---------------------------------------------

            WorkerProgressDetails.objects.create(

                assigned_work=work,

                order=work.customer,

                worker=worker,

                progress=progress_percentage,

                current_stage=current_stage,

                progress_note=progress_note,

                progress_photo=progress_photo,

                progress_video=progress_video,

                revised_completion_date=(
                    revised_completion_date
                    if revised_completion_date
                    else None
                ),

                delay_reason=delay_reason

            )


            # ---------------------------------------------
            # UPDATE ASSIGNED WORK STATUS
            # ---------------------------------------------

            if progress_percentage >= 100:

                work.work_status = "Work Completed"

            else:

                work.work_status = "In Progress"


            work.save(
                update_fields=[
                    "work_status"
                ]
            )


            # ---------------------------------------------
            # ORDER STATUS
            # ---------------------------------------------

            order_status = (
                OrderStatus.objects
                .filter(
                    order=work.customer
                )
                .order_by(
                    "-updated_at"
                )
                .first()
            )


            # ---------------------------------------------
            # REMARK
            # ---------------------------------------------

            worker_name = getattr(
                worker,
                "name",
                "Worker"
            )


            remarks_text = (
                f"Work progress updated to "
                f"{progress_percentage}%. "
                f"Stage: "
                f"{current_stage or 'Not specified'}. "
                f"Updated by {worker_name}."
            )


            if progress_note:

                remarks_text += (
                    f" Note: {progress_note}."
                )


            if delay_reason:

                remarks_text += (
                    f" Delay Reason: {delay_reason}."
                )


            # ---------------------------------------------
            # UPDATE ORDER STATUS
            # ---------------------------------------------

            if order_status:

                order_status.status = "Work In Progress"

                order_status.remarks = remarks_text

                order_status.save()

            else:

                OrderStatus.objects.create(

                    order=work.customer,

                    status="Work In Progress",

                    remarks=remarks_text

                )


        messages.success(
            request,
            "Work progress saved successfully."
        )


        return redirect(
            "update_progress",
            id=work.id
        )


    # =====================================================
    # GET PAGE
    # =====================================================

    context = {

        "work": work,

        "worker": worker,

        "current_order_status":
            current_order_status,

        "progress_history":
            progress_history,

        "latest_progress":
            latest_progress,

        # IMPORTANT
        "selected_update":
            latest_progress,

    }


    return render(
        request,
        "update_progress.html",
        context
    )


from django.shortcuts import render, redirect, get_object_or_404

from .models import (
    Workers,
    assigned_Work,
    WorkerProgressDetails,
    OrderStatus
)


def work_in_progress(request):

    # =====================================================
    # GET LOGGED-IN WORKER
    # =====================================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # =====================================================
    # GET WORKER
    # =====================================================

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # =====================================================
    # GET ALL WORK IN PROGRESS ORDERS
    # FOR THIS WORKER
    # =====================================================

    works = assigned_Work.objects.filter(
        worker=worker,
        work_status="In Progress"
    ).select_related(
        "worker",
        "customer"
    ).order_by(
        "-assigned_date"
    )


    # =====================================================
    # ADD DETAILS FOR EACH WORK
    # =====================================================

    work_data = []


    for work in works:

        # -------------------------------------------------
        # ALL PROGRESS UPDATES
        # -------------------------------------------------

        progress_history = WorkerProgressDetails.objects.filter(
            assigned_work=work
        ).order_by(
            "updated_at"
        )


        # -------------------------------------------------
        # LATEST PROGRESS
        # -------------------------------------------------

        latest_progress = progress_history.order_by(
            "-updated_at"
        ).first()


        # -------------------------------------------------
        # ORDER STATUS
        # -------------------------------------------------

        order_status = OrderStatus.objects.filter(
            order=work.customer
        ).order_by(
            "-updated_at"
        ).first()


        # -------------------------------------------------
        # ADD EVERYTHING
        # -------------------------------------------------

        work_data.append({

            "work": work,

            "progress_history": progress_history,

            "latest_progress": latest_progress,

            "order_status": order_status,

        })


    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "worker": worker,

        "work_data": work_data,

    }


    # =====================================================
    # RENDER
    # =====================================================

    return render(
        request,
        "work_in_progress.html",
        context
    )


from django.shortcuts import render
from django.db.models import Avg
from datetime import date, timedelta

from .models import WorkerProgressDetails


from datetime import date, timedelta

from django.shortcuts import render
from django.db.models import Avg

from .models import assigned_Work, WorkerProgressDetails


def admin_workinprogress(request):

    # ---------------------------------------------------------
    # GET ONLY WORKS THAT ARE CURRENTLY IN PROGRESS
    # FROM assigned_Work TABLE
    # ---------------------------------------------------------

    in_progress_works = (
        assigned_Work.objects
        .select_related(
            'customer',
            'worker'
        )
        .filter(
            work_status="In Progress"
        )
        .order_by('-assigned_date')
    )


    # ---------------------------------------------------------
    # ACTIVE WORK COUNT
    # ---------------------------------------------------------

    active_count = in_progress_works.count()


    # ---------------------------------------------------------
    # GET LATEST PROGRESS FOR THESE WORKS
    # ---------------------------------------------------------

    progress_details = []

    for work in in_progress_works:

        latest_progress = (
            WorkerProgressDetails.objects
            .filter(
                assigned_work=work
            )
            .order_by(
                '-updated_at',
                '-id'
            )
            .first()
        )

        progress_details.append({
            'work': work,
            'progress': latest_progress
        })


    # ---------------------------------------------------------
    # AVERAGE PROGRESS
    # ---------------------------------------------------------

    progress_values = [
        item['progress'].progress
        for item in progress_details
        if item['progress'] is not None
    ]

    if progress_values:
        average_progress = round(
            sum(progress_values) / len(progress_values)
        )
    else:
        average_progress = 0


    # ---------------------------------------------------------
    # DUE WITHIN NEXT 7 DAYS
    # ---------------------------------------------------------

    today = date.today()

    next_week = today + timedelta(days=7)

    due_soon_count = in_progress_works.filter(
        expected_completion_date__range=[
            today,
            next_week
        ]
    ).count()


    # ---------------------------------------------------------
    # DELAYED WORK
    # ---------------------------------------------------------

    delayed_count = 0

    for item in progress_details:

        latest_progress = item['progress']

        if (
            latest_progress
            and latest_progress.delay_reason
        ):
            delayed_count += 1


    # ---------------------------------------------------------
    # CONTEXT
    # ---------------------------------------------------------

    context = {

        'progress_details': progress_details,

        'active_count': active_count,

        'average_progress': average_progress,

        'due_soon_count': due_soon_count,

        'delayed_count': delayed_count,

    }


    return render(
        request,
        'admin_workinprogress.html',
        context
    )
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.db.models import Q
from django.utils import timezone

from django.db.models import Q, OuterRef, Subquery

from .models import (
    Notification,
    assigned_Work,
    WorkerProgressDetails
)


def admin_notifications(request):

    # =====================================================
    # EXPECTED COMPLETION DATE
    # From assigned_Work
    # =====================================================

    expected_completion_subquery = (
        assigned_Work.objects
        .filter(
            customer=OuterRef("order"),
            worker=OuterRef("worker")
        )
        .order_by("-id")
        .values("expected_completion_date")[:1]
    )


    # =====================================================
    # REVISED COMPLETION DATE
    # From WorkerProgressDetails
    # =====================================================

    revised_completion_subquery = (
        WorkerProgressDetails.objects
        .filter(
            order=OuterRef("order"),
            worker=OuterRef("worker"),
            revised_completion_date__isnull=False
        )
        .order_by("-updated_at", "-id")
        .values("revised_completion_date")[:1]
    )


    # =====================================================
    # GET NOTIFICATIONS
    # =====================================================

    notifications = (
        Notification.objects

        .select_related(
            "order",
            "worker"
        )

        .annotate(
            notification_expected_completion=
                Subquery(
                    expected_completion_subquery
                ),

            notification_revised_completion=
                Subquery(
                    revised_completion_subquery
                )
        )

        .order_by(
            "-created_at"
        )
    )


    # =====================================================
    # PENDING COUNT
    # =====================================================

    pending_count = (
        notifications
        .filter(
            Q(admin_response__isnull=True) |
            Q(admin_response="")
        )
        .count()
    )


    # =====================================================
    # RESPONDED COUNT
    # =====================================================

    responded_count = (
        notifications
        .exclude(
            admin_response__isnull=True
        )
        .exclude(
            admin_response=""
        )
        .count()
    )


    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "notifications": notifications,

        "pending_count": pending_count,

        "responded_count": responded_count,

    }


    # =====================================================
    # RENDER
    # =====================================================

    return render(
        request,
        "admin_notifications.html",
        context
    )
def mark_notification_read(request, notification_id):

    notification = get_object_or_404(
        Notification,
        id=notification_id
    )

    notification.is_read = True

    notification.save(
        update_fields=["is_read"]
    )

    return JsonResponse({
        "success": True,
        "message": "Notification marked as read."
    })

def admin_notification_response(request):

    if request.method != "POST":
        return redirect("admin_notifications")

    notification_id = request.POST.get(
        "notification_id"
    )

    admin_response = request.POST.get(
        "admin_response",
        ""
    ).strip()

    # ==========================================
    # VALIDATION
    # ==========================================

    if not notification_id:

        messages.error(
            request,
            "Notification ID is missing."
        )

        return redirect("admin_notifications")


    if not admin_response:

        messages.error(
            request,
            "Response cannot be empty."
        )

        return redirect("admin_notifications")


    # ==========================================
    # GET NOTIFICATION
    # ==========================================

    notification = get_object_or_404(
        Notification,
        id=notification_id
    )


    # ==========================================
    # SAVE ADMIN RESPONSE
    # ==========================================

    notification.admin_response = admin_response

    notification.responded_at = timezone.now()

    notification.is_read = True

    notification.save(
        update_fields=[
            "admin_response",
            "responded_at",
            "is_read"
        ]
    )


    # ==========================================
    # SUCCESS
    # ==========================================

    messages.success(
        request,
        "Response sent successfully."
    )

    return redirect(
        "admin_notifications"
    )
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Workers, Notification


def worker_notifications(request):

    # =====================================================
    # GET LOGGED-IN WORKER
    # =====================================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # =====================================================
    # GET WORKER
    # =====================================================

    worker = Workers.objects.filter(
        id=worker_id
    ).first()

    if not worker:
        request.session.flush()
        return redirect("/login/")


    # =====================================================
    # GET WORKER NOTIFICATIONS
    # =====================================================

    notifications = Notification.objects.filter(
        worker=worker
    ).select_related(
        "order"
    ).order_by(
        "-created_at"
    )


    # =====================================================
    # COUNTS
    # =====================================================

    total_count = notifications.count()

    waiting_count = notifications.filter(
        admin_response__isnull=True
    ).count()

    responded_count = notifications.exclude(
        admin_response__isnull=True
    ).exclude(
        admin_response=""
    ).count()


    # =====================================================
    # CONTEXT
    # =====================================================

    context = {

        "worker": worker,

        "notifications": notifications,

        "total_count": total_count,

        "waiting_count": waiting_count,

        "responded_count": responded_count,

    }


    # =====================================================
    # RENDER PAGE
    # =====================================================

    return render(
        request,
        "worker_notifications.html",
        context
    )


from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Workers, Notification, assigned_Work


def worker_send_message(request):

    # ==========================================
    # GET LOGGED-IN WORKER
    # ==========================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # ==========================================
    # GET WORKER
    # ==========================================

    worker = Workers.objects.filter(
        id=worker_id
    ).first()

    if not worker:
        request.session.flush()
        return redirect("/login/")


    # ==========================================
    # GET ASSIGNED ORDERS
    # ==========================================

    assigned_orders = assigned_Work.objects.filter(
        worker=worker
    ).select_related(
        "customer"
    ).order_by("-id")


    # ==========================================
    # SEND MESSAGE
    # ==========================================

    if request.method == "POST":

        customer_id = request.POST.get("order_id")
        current_stage = request.POST.get("current_stage")
        progress = request.POST.get("progress")
        message_text = request.POST.get("message")


        # --------------------------------------
        # VALIDATION
        # --------------------------------------

        if not customer_id:
            messages.error(
                request,
                "Please select a preorder."
            )

            return redirect("worker_send_notifications")


        if not message_text:
            messages.error(
                request,
                "Please enter your message."
            )

            return redirect("worker_send_notifications")


        # --------------------------------------
        # MAKE SURE ORDER IS ASSIGNED
        # --------------------------------------

        assigned_order = assigned_Work.objects.filter(
            worker=worker,
            customer_id=customer_id
        ).select_related(
            "customer"
        ).first()


        if not assigned_order:

            messages.error(
                request,
                "This preorder is not assigned to you."
            )

            return redirect(
                "worker_send_notifications"
            )


        # --------------------------------------
        # CREATE NOTIFICATION
        # --------------------------------------

        Notification.objects.create(

            customer=assigned_order.customer,

            worker=worker,

            message=message_text,

            current_stage=current_stage,

            progress=progress or 0

        )


        # --------------------------------------
        # SUCCESS
        # --------------------------------------

        messages.success(
            request,
            "Your message has been sent to the admin."
        )

        return redirect(
            "worker_notifications"
        )


    # ==========================================
    # PAGE
    # ==========================================

    context = {

        "worker": worker,

        "assigned_orders": assigned_orders,

    }


    return render(
        request,
        "worker_send_message.html",
        context
    )



from django.contrib import messages

from .models import Workers, Notification, assigned_Work

from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Workers, Notification, assigned_Work


def worker_send_notifications(request):

    # ==========================================
    # GET LOGGED-IN WORKER
    # ==========================================

    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # ==========================================
    # GET WORKER
    # ==========================================

    worker = Workers.objects.filter(
        id=worker_id
    ).first()

    if not worker:
        request.session.flush()
        return redirect("/login/")


    # ==========================================
    # GET ASSIGNED ORDERS
    # ==========================================

    assigned_orders = assigned_Work.objects.filter(
        worker=worker
    ).select_related(
        "customer"
    ).order_by("-id")


    # ==========================================
    # WHEN SEND MESSAGE IS CLICKED
    # ==========================================

    if request.method == "POST":

        customer_id = request.POST.get("order_id")
        current_stage = request.POST.get("current_stage")
        progress = request.POST.get("progress")
        message_text = request.POST.get("message")


        # ======================================
        # VALIDATION
        # ======================================

        if not customer_id:

            messages.error(
                request,
                "Please select a preorder."
            )

            return redirect(
                "worker_send_notifications"
            )


        if not message_text:

            messages.error(
                request,
                "Please enter a message."
            )

            return redirect(
                "worker_send_notifications"
            )


        # ======================================
        # FIND ASSIGNED WORK
        # ======================================

        assigned_order = assigned_Work.objects.filter(
            worker=worker,
            customer_id=customer_id
        ).select_related(
            "customer"
        ).first()


        if not assigned_order:

            messages.error(
                request,
                "This preorder is not assigned to you."
            )

            return redirect(
                "worker_send_notifications"
            )


        # ======================================
        # SAVE TO NOTIFICATION MODEL
        # ======================================

        Notification.objects.create(

            order=assigned_order.customer,

            worker=worker,

            message=message_text,

            current_stage=current_stage,

            progress=int(progress or 0),

            is_read=False

        )


        # ======================================
        # SUCCESS
        # ======================================

        messages.success(
            request,
            "Message sent to admin successfully."
        )


        return redirect(
            "worker_notifications"
        )


    # ==========================================
    # DISPLAY FORM
    # ==========================================

    context = {
        "worker": worker,
        "assigned_orders": assigned_orders,
    }


    return render(
        request,
        "worker_send_message.html",
        context
    )


from django.shortcuts import render, redirect, get_object_or_404

from .models import Workers, assigned_Work


def completed_orders(request):

    # -------------------------------------------------
    # Get logged-in worker
    # -------------------------------------------------
    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/login/")


    # -------------------------------------------------
    # Get worker
    # -------------------------------------------------
    worker = get_object_or_404(
        Workers,
        id=worker_id
    )


    # -------------------------------------------------
    # Get completed orders for this worker
    # -------------------------------------------------
    completed_orders = (
        assigned_Work.objects
        .filter(
            worker=worker,
            work_status="Work Completed"
        )
        .select_related(
            "customer",
            "worker"
        )
        .order_by("-completion_date")
    )


    # -------------------------------------------------
    # Send data to template
    # -------------------------------------------------
    context = {
        "worker": worker,
        "completed_orders": completed_orders,
    }


    return render(
        request,
        "completed_orders.html",
        context
    )

from django.shortcuts import render
from .models import assigned_Work, Workers


def admin_completed_orders(request):

    completed_orders = (
        assigned_Work.objects
        .filter(
            work_status="Work Completed"
        )
        .select_related(
            "customer",
            "worker"
        )
        .order_by("-id")
    )

    workers = Workers.objects.all().order_by("name")

    context = {
        "completed_orders": completed_orders,
        "workers": workers,
    }

    return render(
        request,
        "admin_completed_orders.html",
        context
    )

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from .models import AdminSettings


def admin_settings(request):
    user = User.objects.first()

    if user is None:
        user = User.objects.create_user(
            username="admin",
            password=None
        )

    settings, created = AdminSettings.objects.get_or_create(
        user=user
    )

    if request.method == "POST":
        section = request.POST.get("section", "profile")

        if section == "profile":
            settings.admin_name = request.POST.get(
                "admin_name", ""
            ).strip()

            settings.email = request.POST.get(
                "email", ""
            ).strip()

            settings.phone = request.POST.get(
                "phone", ""
            ).strip()

            settings.save()

        return redirect("admin_settings")

    return render(
        request,
        "admin_settings.html",
        {"settings": settings}
    )



from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.db import IntegrityError

from .models import AdminProfile


def admin_myprofile(request):
    # Get the existing administrator user
    user = User.objects.first()

    if user is None:
        messages.error(
            request,
            "No administrator user exists. Please create a user first."
        )
        return redirect("home")

    # Get or create the administrator's profile
    profile, created = AdminProfile.objects.get_or_create(
        user=user,
        defaults={
            "name": user.get_full_name() or user.username,
            "email": user.email or f"{user.username}@fabroses.local",
            "phone": "",
        }
    )

    if request.method == "POST":
        name = request.POST.get("admin_name", "").strip()
        email = request.POST.get("email", "").strip()
        phone = request.POST.get("phone", "").strip()

        if not name or not email:
            messages.error(
                request,
                "Name and email are required."
            )
            return redirect("admin_myprofile")

        # Check whether another profile uses this email
        if AdminProfile.objects.filter(
            email=email
        ).exclude(pk=profile.pk).exists():
            messages.error(
                request,
                "This email address is already in use."
            )
            return redirect("admin_myprofile")

        profile.name = name
        profile.email = email
        profile.phone = phone

        # Save optional profile fields if they exist in your model
        if hasattr(profile, "gender"):
            profile.gender = request.POST.get("gender", "").strip()

        if hasattr(profile, "address"):
            profile.address = request.POST.get("address", "").strip()

        if hasattr(profile, "date_of_birth"):
            profile.date_of_birth = (
                request.POST.get("date_of_birth") or None
            )

        # Update image only when a new image is uploaded
        uploaded_image = request.FILES.get("image")

        if uploaded_image:
            if uploaded_image.size > 5 * 1024 * 1024:
                messages.error(
                    request,
                    "The profile image must be smaller than 5 MB."
                )
                return redirect("admin_myprofile")

            if uploaded_image.content_type not in (
                "image/jpeg",
                "image/png",
                "image/webp",
            ):
                messages.error(
                    request,
                    "Upload a JPG, PNG, or WEBP image."
                )
                return redirect("admin_myprofile")

            if hasattr(profile, "image"):
                profile.image = uploaded_image

        try:
            profile.save()
        except IntegrityError:
            messages.error(
                request,
                "Could not save the profile. Check that the email is unique."
            )
            return redirect("admin_myprofile")

        messages.success(
            request,
            "Admin profile updated successfully."
        )
        return redirect("admin_myprofile")

    return render(
        request,
        "admin_myprofile.html",
        {
            "profile": profile,
        }
    )
from django.shortcuts import render, get_object_or_404, redirect

from .models import (
    Workers,
    assigned_Work,
    WorkerProgressDetails
)


def worker_completed_details(request, id):

    # Get logged-in worker
    worker_id = request.session.get("worker_id")

    if not worker_id:
        return redirect("/")

    worker = get_object_or_404(
        Workers,
        id=worker_id
    )

    # Completed work statuses
    completed_statuses = [
        "Work Completed",
        "Ready for Delivery",
        "Delivered",
    ]

    # Get completed work assigned to this worker
    work = get_object_or_404(
        assigned_Work.objects.select_related(
            "customer",
            "worker"
        ),
        id=id,
        worker=worker,
        work_status__in=completed_statuses
    )

    # Get progress history for this worker and this work
    progress_updates = WorkerProgressDetails.objects.filter(
        assigned_work=work,
        worker=worker
    ).order_by("-updated_at")

    context = {
        "worker": worker,
        "work": work,
        "progress_updates": progress_updates,
    }

    return render(
        request,
        "worker_completed_details.html",
        context
    )