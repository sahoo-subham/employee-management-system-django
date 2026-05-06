from datetime import datetime
from django.http import HttpResponse
from django.shortcuts import render
from .models import Employee, Role, Department
from django.db.models import Q
# Create your views here.

def index(request):
    return render(request,'index.html')

def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    return render(request,'all_emp.html',context)

def add_emp(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        salary = int(request.POST['salary'])
        bonus = int(request.POST['bonus'])
        phone = int(request.POST['phone'])
        dept = request.POST['dept']
        role = request.POST['role']
        new_emp = Employee(first_name=first_name, last_name=last_name, salary=salary, bonus=bonus, phone=phone, dept_id=dept, role_id=role, hire_date=datetime.now())
        new_emp.save()
        return render(request,'success.html')
    else:
        return render(request,'add_emp.html',{'dept': Department.objects.all(), 'role': Role.objects.all()})

def remove_emp(request, pk=None):
    if pk:
        try:
            emp_to_remove = Employee.objects.get(id=pk)
            emp_to_remove.delete()
            return render(request,'success.html')
        except Employee.DoesNotExist:
            return HttpResponse('Employee not found!')
    emp = Employee.objects.all()
    return render(request,'remove_emp.html',{'emps': emp})

def filter_emp(request):
    if request.method == 'POST':
        name = request.POST['name']
        dept = request.POST['department']
        role = request.POST['role']
        emps = Employee.objects.all()
        if name:
            emps = emps.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name))
        if dept:
            emps = emps.filter(dept__name__icontains=dept)
        if role:
            emps = emps.filter(role__name__icontains=role)
        context = {
            'emps': emps
        }
        return render(request,'all_emp.html',context)
    return render(request,'filter_emp.html')
