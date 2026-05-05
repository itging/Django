from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required


def home(request):
    """Página de inicio: muestra el formulario de login.
    Si el usuario ya está autenticado, redirige al dashboard."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'home.html')


@login_required(login_url='home')
def dashboard(request):
    """Dashboard principal después de iniciar sesión."""
    return render(request, 'dashboard.html')


def login_user(request):
    """Procesa las credenciales enviadas por el formulario de login."""
    if request.method != 'POST':
        return redirect('home')

    username = request.POST.get('username', '').strip()
    password = request.POST.get('password', '').strip()

    if not username or not password:
        messages.error(request, 'Por favor completa ambos campos.')
        return redirect('home')

    user = authenticate(request, username=username, password=password)
    if user is not None:
        login(request, user)
        return redirect('dashboard')

    messages.error(request, 'Credenciales incorrectas. Verifica tu usuario y contraseña.')
    return redirect('home')


def logout_user(request):
    """Cierra la sesión del usuario y redirige al login."""
    logout(request)
    messages.success(request, 'You have been Logged Out!')
    return redirect('home')


def register_user(request):
    """Registra un nuevo usuario."""
    if request.user.is_authenticated:
        return redirect('dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1', '').strip()
        password2 = request.POST.get('password2', '').strip()
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()

        # Validaciones
        if not all([username, email, password1, password2]):
            messages.error(request, 'Por favor completa todos los campos obligatorios.')
            return redirect('register')

        if password1 != password2:
            messages.error(request, 'Las contraseñas no coinciden.')
            return redirect('register')

        if len(password1) < 6:
            messages.error(request, 'La contraseña debe tener al menos 6 caracteres.')
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'El nombre de usuario ya existe.')
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, 'El email ya está registrado.')
            return redirect('register')

        # Crear usuario
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password1,
            first_name=first_name,
            last_name=last_name
        )
        messages.success(request, '¡Registro exitoso! Ahora inicia sesión con tus credenciales.')
        return redirect('home')

    return render(request, 'register.html')