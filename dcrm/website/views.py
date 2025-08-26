from django.shortcuts import render,redirect#type: ignore
from django.contrib.auth import authenticate, login, logout#type: ignore
from django.contrib  import messages#type: ignore
from .forms import SignUpForm, AddRecordForm#type: ignore
from .models import Record#type: ignore
# Create your views here.
def home(request):
    #check if the user is authenticated
    records=Record.objects.all()
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        #Authenticate the user
        user= authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)    
            messages.success(request, 'Login successful')
            return redirect('home')
        else:
            messages.error(request, 'Invalid credentials')
            return render(request, 'home.html', {})
          # return redirect('login')
    else:
        return render(request, 'home.html',{'records':records})  # Render the home page template

def login_user(reqest):
    pass

def logout_user(request):
    logout(request)
    messages.success(request, 'Logged out successfully')
    return redirect('home')  # Redirect to home page after logout 

def register_user(request):
    if request.method =='POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            # return redirect('home')
            # Authenticate and login the user
            username=form.cleaned_data['username'] 
            password=form.cleaned_data['password1']
            user=authenticate(username=username, password=password)
            login(request,user)
            messages.success(request, 'Registration successful')
            return redirect('home')
    else:
        form=SignUpForm()        
        return render(request, 'register.html',{'form':form})
    return render(request, 'register.html',{'form':form})

def customer_record(request, pk):
    if request.user.is_authenticated:
        #Look up the record
        customer_record=Record.objects.get(id=pk)
        return render(request, 'record.html', {'customer_record':customer_record})
    else:
        messages.error(request, 'You must be logged in to view that page')
        return redirect('home')
    
def delete_record(request, pk):
    if request.user.is_authenticated:
        delete_it=Record.objects.get(id=pk)
        delete_it.delete()
        messages.success(request, 'Record deleted successfully')
        return redirect('home')
    else:
        messages.error(request, 'You must be logged in to do that')
        return redirect('home')

def add_record(request):
    form=AddRecordForm(request.POST or None)
    if request.user.is_authenticated:
        if request.method=='POST':
            if form.is_valid():
                form.save()
                messages.success(request, 'Record added successfully')
                return redirect('home')
        else:
            form=AddRecordForm()
            return render(request, 'add_record.html', {'form':form})
    else:
        messages.error(request, 'You must be logged in to do that')
        return redirect('home')
    
def update_record(request, pk):
    if request.user.is_authenticated:
        current_record = Record.objects.get(id=pk)
        form = AddRecordForm(request.POST or None, instance=current_record)
        if form.is_valid():
            form.save()
            messages.success(request, 'Record updated successfully')
            return redirect('home')
        return render(request, 'update_record.html', {
            'form': form,
            'customer_record': current_record 
        })
    else:
        messages.error(request, 'You must be logged in to do that')
        return redirect('home')




        
    