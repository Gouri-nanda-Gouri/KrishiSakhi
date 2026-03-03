from django.shortcuts import render

# Create your views here.
def Sum(request):
    if request.method=='POST':
        num1=int(request.POST.get('txt_num1'))
        num2=int(request.POST.get('txt_num2'))
        sum=num1+num2
        return render(request,'Basics/Sum.html',{'data':sum})
    else:
        return render(request,('Basics/Sum.html'))

def Largest(request):
    if request.method=='POST':
        num1=int(request.POST.get('txt_num1'))
        num2=int(request.POST.get('txt_num2'))
        if num1>num2:
            greater=num1
        else:
            greater=num2
        return render(request,'Basics/Largest.html',{'data':greater})
    else:
        return render(request,'Basics/Largest.html')
        

             

