from django.shortcuts import render,redirect
from django.views import View
from .models import Student

class SMSHomeView(View):

    def GET(self,request):
        return render(request,'studentapp/home.html')
    
class SMSDisplayAllView(View):

     def get(self, request):
          student_db = Student.objects.all()
          context = {"data":student_db}
          return render(request,'studentapp/display.html',context)
        
class SMSDisplayAllView(View):
     
     def get(self,request):
          Student_db = Student.objects.all()
          context ={"data": Student_db}
          return render(request,'studentapp/display.html',context)
     
     
class SMSInsertStudentappView(View):
     
     def get(self,request):
          return render(request,'studentapp/insert.html')
     
     def post(self,request):
          r = request.POST.get('rn')
          n = request.POST.get('nm')
          m = request.POST.get('mk')

          s1 = Student(roll=r, name=n, marks=m)
          s1.save()
          return redirect('/display-all/')
     
class SMSUpdateStudentappView(View):
     def post(self,request,roll):

          updated_n = request.POST.get('nm')
          updated_m = request.POST.get('mk')

          S1.name = updated_n
          Student.marks = updated_m
          Student.save()
          return redirect("/display-all/")

     

    
     

     

        
