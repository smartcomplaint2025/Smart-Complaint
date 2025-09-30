from django.db import models

# Create your models here.
class LoginModel(models.Model):
    username=models.CharField(max_length=100, null=True, blank=True)
    password=models.CharField(max_length=100, null=True, blank=True)
    usertype=models.CharField(max_length=100, null=True, blank=True)

class Users(models.Model):
    Name=models.CharField(max_length=100, null=True, blank=True)
    Age=models.BigIntegerField( null=True, blank=True)
    LoginId=models.ForeignKey(LoginModel,on_delete=models.CASCADE, null=True, blank=True)   
    Mobile=models.BigIntegerField( null=True, blank=True) 
    Gender=models.CharField(max_length=100, null=True, blank=True)
    Place=models.CharField(max_length=100, null=True, blank=True)
    Email=models.CharField(max_length=100, null=True, blank=True)

class Authority(models.Model):
    Authorityname=models.CharField(max_length=100, null=True, blank=True)  
    Authorityemail=models.CharField(max_length=100, null=True, blank=True)
    Branch=models.CharField(max_length=100, null=True, blank=True)  
    Location=models.CharField(max_length=100, null=True, blank=True)
    ContactNo=models.BigIntegerField( null=True, blank=True)

class Complaint(models.Model):
    UsersId=models.ForeignKey(Users,on_delete=models.CASCADE, null=True, blank=True)
    Complaint=models.CharField(max_length=100, null=True, blank=True)
    Date=models.DateField(null=True, blank=True)  
    Reply=models.CharField(max_length=100,null=True, blank=True)

class ComplaintToAuthority(models.Model):
    AuthorityId=models.ForeignKey(Authority,on_delete=models.CASCADE,null=True,blank=True)
    UsersId=models.ForeignKey(Users,on_delete=models.CASCADE, null=True, blank=True)
    Complaints=models.CharField(max_length=100, null=True, blank=True)
    ComplaintImage=models.ImageField(null=True, blank=True)  
    Reply=models.CharField(max_length=100, null=True, blank=True)

class AssignTable(models.Model):
    ComplaintToAuthorityId=models.ForeignKey(ComplaintToAuthority,on_delete=models.CASCADE,null=True,blank=True)
    Status=models.CharField(max_length=100, null=True, blank=True)
    
class Feedback(models.Model):
    UserId=models.ForeignKey(Users,on_delete=models.CASCADE, null=True, blank=True)
    Feedback=models.CharField(max_length=100, null=True, blank=True)
    FeedbackDate=models.DateField(null=True, blank=True)  
