from django.shortcuts import redirect
from functools import wraps

def user_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.session.get('email'):
            from .models import User
            user = User.objects.get(email=request.session['email'])
            if user.usertype == 'customer':
                return view_func(request, *args, **kwargs)
        return redirect('login')
    return _wrapped_view

def leaser_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.session.get('email'):
            from .models import User
            user = User.objects.get(email=request.session['email'])
            if user.usertype == 'leaser':
                return view_func(request, *args, **kwargs)
        return redirect('login')
    return _wrapped_view
