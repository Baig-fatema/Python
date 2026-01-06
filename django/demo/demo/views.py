from django.http import HttpResponse,HttpResponseRedirect  #import
from django.shortcuts import render,redirect
from .forms import userForm
def aboutus(request):
    # return HttpResponse("Welcome to about Us")
    return render(request,'about.html')
def service(request):
    # return HttpResponse("Welcome to about Us")
    return render(request,'service.html')

def course(request):
    return HttpResponse("Courses")

#dynamic page
'''
int
string
slug
'''
#using int
def courseDetails(request,course_id):
    return HttpResponse(course_id)
#string
def courseDetailsString(request,cousrse_str):
    return HttpResponse(cousrse_str)

#slug
def courseDetailsSlug(request,cousrse_slug):
    return HttpResponse(cousrse_slug)

# #any type dynamic url
# def courseDetailsParam(request,cousrse_det):
#     return HttpResponse(cousrse_det)


#rendering html template 
def homePage(request):
    return render(request,"index.html")

#passing data from a django view to a template
def contactUs(request):
    #dynamically rendering data on template
    #create dict 
    data={
        'title':'contact us',
        'name':'fatema',
        'courses':['php','python','java'], #list
        'student_details':[  #list of dictionaries
            {'name':'pradeep',
             'phone':'9421790932'},
             {
                 'name':'Amena',
                 'phone':'7629086745'
             }
        ],
        'numbers':[10,20,30,40,50]
    }
    return render(request,'contact.html',data)

#managing static files
def musicPlayer(request):
    return render(request,'musicPlayer.html')

def userForms(request):
    # using get
    # try:
    #     uname=request.GET('username')
    #     email=request.GET('email')
    #     password=request.GET('password')
    #     confirm_password=request.GET('confirm-password')
    #     print(uname,email,password,confirm_password)
    # except:
    #     print("Error")   
    #using post
    try:
        uname=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')
        confirm_password=request.POST.get('confirm-password')
        print(uname,email,password,confirm_password)
        #return HttpResponseRedirect('/about/')  #redirect to about page when signup
        #return redirect('/about/')  #redirect to about page when signup
    except:
        print("Error")  
    return render(request,'UserForm.html')


#form using python script (forms.py)

def Forms(request):
    fm=userForm()

    try:
        name=request.POST.get('name')
        email=request.POST.get('email')
        password=request.POST.get('password')
        print(name,email,password)
        data={
            'form':fm,
        }
        # return redirect('/about/')
    except:
        print('error')
    return render(request,'form.html',data)    


def calculator(request):
    c=''
    try:
        if request.method=='POST':
            val1=eval(request.POST.get('val1'))
            val2=eval(request.POST.get('val2'))
            opr=request.POST.get('opt')
            if opr == '+':
                c=val1+val2
            elif opr=='x':
                c=val1*val1
            elif opr=='-':
                c=val1-val2
            elif opr=='/':
                c=val1/val2 
            print(c)       
    except:
        c='Invalid'    
        print(c)
    return render(request,'calculator.html',{'c':c})

def evenodd(request):
    msg=''
    try:
        if request.method=='POST':
            val=eval(request.POST.get('val1'))
            if(val%2==0):
                msg=f"{val} is Even"
            else:
                msg=f"{val} is odd"
    except:
        msg='Invalid'
    return render(request,'evenodd.html',{'msg':msg})   

def marksheet(request):
    try:
        if request.method == 'POST':
            val1=eval(request.POST.get('val1'))
            val2=eval(request.POST.get('val2'))
            val3=eval(request.POST.get('val3'))
            val4=eval(request.POST.get('val4'))
            val5=eval(request.POST.get('val5'))
            tot=val1+val2+val3+val4+val5
            per=((tot)*100)/500
            print(per)
            if per>80 and per<=90:
                div='B'
            elif per>90 and per<=100:
                div='A'
            elif per>70 and per<=80:
                div='C'
            elif per>50 and per<=70:
                div='D'
            elif per>300 and per<=50:
                div='E'
            else:
                div='FAIL'    
                data={
                    'per':per,
                    'div':div,
                    'tot':tot
                }  
            print(data)
        return render(request,'marksheet.html',data)      
    except:
        div='Invalid inputs'        
    return render(request,'marksheet.html')                 
