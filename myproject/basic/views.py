from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
import math

# Create your views here.
def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def sample(request):
    print(request)
    qp1=request.GET.get("name")
    qp2=request.GET.get("city")
    return HttpResponse(f"{qp1} is from {qp2}")

def simple(request):
    return HttpResponse("hello")

def sample1(request):
    info={"data":[{"name":"chinni","age":"20","city":"hyd"},{"name":"puppy","age":"20","city":"hyd"},{"name":"aadhvika","age":"20","city":"hyd"},{"name":"arthi","age":"20","city":"hyd"},{"name":"advaith","age":"20","city":"hyd"}]}
    return JsonResponse(info)

def productInfo(request):
    product=request.GET.get("product",'mobile')
    quantity=int(request.GET.get("quantity",'1'))
    price=int(request.GET.get("price",'20000'))
    data={"product":product,"quantity":quantity,"price":price,"total":price * quantity}
    return JsonResponse(data)


data=[1,2,3,4,5,6,7,8,9.10]
def filteringData(request):
    filteredData=[]
    qp=int(request.GET.get("num",3))
    for x in data:
        if x%qp==0:
            filteredData.append(x)
    return JsonResponse({"data":filteredData})  

stu_data=[{"name":"chinni","age":"20","city":"hyd"},{"name":"puppy","age":"20","city":"bnglr"},{"name":"aadhvika","age":"20","city":"hyd"},{"name":"arthi","age":"20","city":"bnglr"},{"name":"advaith","age":"20","city":"hyd"}]     
def student_data(request):
    new_data=[]
    city=request.GET.get("city","hyd")
    for stu in stu_data:
        if stu["city"]==city:
            new_data.append(stu)
    return JsonResponse({"stu_data":new_data})
    
def pagination(request):
    data=['apple','banana','orange','pomagranate','mango','grapes','kiwi','dragon','custard-apple','pine-apple','greenapple','avacado']
    page=int(request.GET.get("page",1))
    limit=int(request.GET.get("limit",3))   
    start=(page-1)*limit
    end=page*limit
    total_pages=math.ceil(len(data)/limit)
    res=data[start:end]
    result={"page":page,"total_pages":total_pages,"data":res}
    return JsonResponse(result) 