from django.shortcuts import render
from django.views import View
from django.http import HttpResponse

from ComplaintApp.models import *

# Create your views here.
class LoginView(View):
    def get(self,request):
        return render(request,'administration/login.html')
    def post(self,request):
        username=request.POST['username']
        password=request.POST['password']

        try:
            obj=LoginModel.objects.get(username=username,password=password)
            request.session['user_id']=obj.id
    
            #Handle based on user type
            if obj.usertype=='admin':
                return HttpResponse('''<script>alert("Welcome Back");window.location='/home'</script>''')
            else:
                return HttpResponse('''<script>alert("User Not Found");window.location='/'</script>''')
        except LoginModel.DoesNotExist:
            # Handle case where login details donot exist
            return HttpResponse('''<script>alert("Invalid username or password"):window.location='/'</script>''')

class AddAuthority(View):
    def get(self,request):
        return render(request,'administration/add authority.html')

class ViewAuthority(View):
    def get(self,request):
        return render(request,'administration/viewauthority.html')
    
class ViewUser(View):
    def get(self,request):
        return render(request,'administration/viewuser.html')  

class ViewComplaint(View):
    def get(self,request):
        return render(request,'administration/viewcomplait.html')   

class Feedback(View):
    def get(self,request):
        return render(request,'administration/feedback.html')  

class Home(View):
    def get(self,request):
        return render(request,'administration/home.html')       