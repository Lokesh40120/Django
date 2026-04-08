from django.shortcuts import render, redirect
from .models import *


# Homepage
def employerapphomepage(request):
    return render(request, 'employerapp/employerhomepage.html')


# CRUD Page
def crudfunction(request):
    employees = Employerdetails.objects.all()
    return render(request, 'employerapp/crud.html', {
        'employees': employees
    })


# INSERT
def crud_insert(request):
    if request.method == 'POST':
        empid = request.POST['empid']
        empname = request.POST['empname']
        emploc = request.POST['emploc']
        empphone = request.POST['empphone']
        empemail = request.POST['empemail']

        add = Employerdetails(
            empid=empid,
            empname=empname,
            emploc=emploc,
            empphone=empphone,
            empemail=empemail
        )
        add.save()

        return redirect('crudfunction')

    employees = Employerdetails.objects.all()
    return render(request, 'employerapp/crud.html', {
        'employees': employees
    })


# READ
def read_employee(request):
    employees = Employerdetails.objects.all()
    selected_emp = None

    if request.method == 'POST':
        read_empid = request.POST.get('read_empid')
        selected_emp = Employerdetails.objects.filter(
            empid=read_empid
        ).first()

    return render(request, 'employerapp/crud.html', {
        'employees': employees,
        'selected_emp': selected_emp
    })


# UPDATE
def update_employee(request):
    employees = Employerdetails.objects.all()
    selected_emp = None
    message = None

    if request.method == 'POST':
        empid = request.POST.get('empid')
        selected_emp = Employerdetails.objects.filter(
            empid=empid
        ).first()

        if "update" in request.POST and selected_emp:
            selected_emp.empname = request.POST.get("empname")
            selected_emp.emploc = request.POST.get("emploc")
            selected_emp.empphone = request.POST.get("empphone")
            selected_emp.empemail = request.POST.get("empemail")
            selected_emp.save()
            message = "Employee updated successfully"

    return render(request, "employerapp/crud.html", {
        'employees': employees,
        'update_emp': selected_emp,
        'update_msg': message
    })


# DELETE
def delete_employee(request):
    employees = Employerdetails.objects.all()
    message = None

    if request.method == "POST":
        empid = request.POST.get("empid")
        emp = Employerdetails.objects.filter(empid=empid).first()

        if emp:
            emp.delete()
            message = f"Employee {empid} deleted successfully"
        else:
            message = "Employee not found"

    employees = Employerdetails.objects.all()

    return render(request, "employerapp/crud.html", {
        "employees": employees,
        "delete_msg": message
    })