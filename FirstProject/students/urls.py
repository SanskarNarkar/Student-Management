from django.urls import path,include
from django.contrib import admin
from . import views


urlpatterns=[
    path('home/',views.student_home),
    path('student_add/',views.student_add,name="adding student"),
    path('student_delete/<int:id>',views.student_delete,name='deleting students'),
    path('student_update/<int:id>',views.student_update,name="updating details of student")

]