from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout, get_user_model
from django.contrib.auth.decorators import login_required
from .models import UploadedImage

# note: registration now handled in `users` app; wasteapp views mostly redirect


def index(request):
    return redirect('login')


def register_view(request):
    # legacy entrypoint; forward to new users app
    return redirect('users:register')


def login_view(request):
    User = get_user_model()
    if request.method == 'POST':
        # Accept email (preferred) or username for login
        email = request.POST.get('email')
        username_input = request.POST.get('username')
        password = request.POST.get('password')

        username_to_auth = None
        user_found = False

        if email:
            try:
                user_obj = User.objects.get(email=email)
                username_to_auth = user_obj.username
                user_found = True
            except User.DoesNotExist:
                # Email doesn't exist - redirect to register
                return render(request, 'wasteapp/login.html', {
                    'error': 'No EcoScan account found with this email. Please create an account first.',
                    'redirect_to_register': True,
                    'email': email
                })
        elif username_input:
            username_to_auth = username_input
            try:
                User.objects.get(username=username_input)
                user_found = True
            except User.DoesNotExist:
                return render(request, 'wasteapp/login.html', {
                    'error': 'No EcoScan account found with this username. Please create an account first.',
                    'redirect_to_register': True
                })

        user = None
        if username_to_auth and password and user_found:
            user = authenticate(request, username=username_to_auth, password=password)

        if user is not None:
            login(request, user)
            return redirect('waste_detection:upload')
        elif user_found:
            # Account exists but password is wrong
            return render(request, 'wasteapp/login.html', {'error': 'Invalid password'})
        else:
            return render(request, 'wasteapp/login.html', {'error': 'Invalid credentials'})

    return render(request, 'wasteapp/login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def upload_view(request):
    return redirect('waste_detection:upload')


@login_required
def result_view(request, pk):
    return redirect('waste_detection:result', pk=pk)
