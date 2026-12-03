"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myprojectapp.views import get_data
from myprojectapp.views import home
from django.conf import settings
from django.conf.urls.static import static

#urlpatterns = [
    #path('admin/', admin.site.urls),
   # path('', home),
    #path('api/data/', get_data),

#]



from django.contrib import admin
from django.urls import path
from myprojectapp import views

urlpatterns = [
     path('admin/', admin.site.urls),

    # Open index.html first
    #path('', views.index, name='index'),
     path('', views.admin_dashboard, name='admin_dashboard'),

    # Home page
    path('home/', views.home, name='home'),
    path('index/', views.index, name='index'),
    path('preorder/', views.preorder,name='preorder'),
    path('preorderaction/', views.preorderaction,name='preorderaction'),
    path('preorders/', views.preorders, name='preorders'),

    path('admin_dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('worker/',views.worker,name='worker'),
     path('worker_details/<int:worker_id>/',views.worker_details,name='worker_details'),
    path('assign_worker/', views.assign_woker,name='assign_worker'),
    path('assign_workeraction/', views.assign_workeraction,name='assign_workeraction'),
    path('workers/', views.workers,name='workers'),
    #path('workerss/<int:id>/', views.workerss),
    #path('assign_order/',views.assign_order,name='assign_order'),
    #path('assign_order/<int:customer_id>/<int:worker_id>/',views.assign_order,name='assign_order'),
    #path('selectwoker/',views.assign),
    path('selectworkeraction/',views.selectworkeraction,name='selectworkeraction'),
    #path('selectwoker/<int:id>/', views.select_worker),
    path('selectworker/<int:customer_id>/', views.selectworker, name='selectworker'),
    path('home/',views.loginaction),
    path('worker_dashboard/',views.worker_dashboard,name='worker_dashboard'),
    path('loginaction/',views.loginaction,name='loginaction'),
    path('neworders/<int:id>/',views.neworders,name='neworders'),
    path('accept_order/<int:id>/', views.accept_order),
    #path('completed_order/<int:id>/', views.completed_order,name='completed_order'),
     #path('completed_orders/<int:id>/', views.completed_orders,name='completed_orders'),
    #path('completedorders/',views.completedorders),
    path('trackorder/',views.trackorder,name='trackorder'),
    path('worker_order/<int:worker_id>/',views.worker_order,name='worker_order'),
    path('current_order/<int:id>/',views.current_order,name='current_order'),
    #path('completed_order/<int:id>/',views.completed_order,name='completed_order'),
    path('completed_ordert/<int:id>/',views.completed_ordert,name='completed_ordert'),
    path('editworker/<int:id>/', views.editworker, name='editworker'),
    path('update_worker/<int:id>/', views.update_worker,name='update_worker'),
    path('delete_worker/<int:id>/', views.delete_worker,name='delete_worker'),
    path('order_details/<str:order_id>/',views.order_details,name='order_details'),
    path('update_order/<int:id>/', views.update_order,name='update_order'),
    path('edit_order/<int:id>/', views.edit_order, name='edit_order'),
    path('delete_order/<int:id>/', views.delete_order,name='delete_order'),
    path('assignfabric/',views.assignfabric,name='assignfabric'),
    path('assign_fabric_form/<int:id>/', views.assign_fabric_form,name='assign_fabric_form'),
    path('calender/',views.calender,name='calender'),
    path('my_orderss/',views.my_orderss,name='my_orderss'),
    path("accept_order/<int:id>/",views.accept_order,name="accept_order" ),
    path("pendingw/",views.pendingw,name="pendingw"),
    path("confirm_fabric_received/<int:id>/",views.confirm_fabric_received,name="confirm_fabric_received"),
    path("start_work/<int:id>/",views.start_work,name="start_work"),
    #  path("work_in_progress/<int:id>/",views.work_in_progress,name="work_in_progress"),
     path("update_progress/<int:id>/",views.update_progress,name="update_progress"),
     path("work_in_progress/",views.work_in_progress,name="work_in_progress"),
    path('admin_workinprogress/',views.admin_workinprogress,name='admin_workinprogress'),
    path("admin_notifications/",views.admin_notifications,name="admin_notifications"),
    path("admin_notifications_respond/",views.admin_notification_response, name="admin_notification_response"),
    path("admin_notifications_read/<int:notification_id>/",views.mark_notification_read,name="mark_notification_read"),

    path(
    "worker_notifications/",
    views.worker_notifications,
    name="worker_notifications"
),


    path(
    "worker_send_message/",
    views.worker_send_message,
    name="worker_send_message"
),

path(
    "worker_send_notifications/",
    views.worker_send_notifications,
    name="worker_send_notifications"
),

path(
    "completed_orders/",
    views.completed_orders,
    name="completed_orders"
),

path(
    "admin_completed_orders/",
    views.admin_completed_orders,
    name="admin_completed_orders"
),
path(
    "admin_settings/",
    views.admin_settings,
    name="admin_settings"
),
path(
        "admin_myprofile/",
        views.admin_myprofile,
        name="admin_myprofile"
    ),

path(
    "worker_completed_details/<int:id>/",
    views.worker_completed_details,
    name="worker_completed_details"
),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )