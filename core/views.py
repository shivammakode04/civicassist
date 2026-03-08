from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required

@login_required
def citizen_view(request):
    user = request.user
    
    if not user.is_citizen:
        return redirect('home')
    
    profile = user.citizen_profile
    context = {
        'user': user,
        'full_name': user.full_name,
        'email': user.email,
        'phone_number': user.phone_number,
        'aadhar_number': user.aadhar_number,
        'address': profile.address,
        'city': profile.city,
        'pincode': profile.pincode,
        'user_type': 'Citizen',
    }
    return render(request, 'citizendashboard.html', context)  

@login_required
def official_view(request):
    user = request.user
    
    if not user.is_official:
        return redirect('home')
    
    profile = user.official_profile
    context = {
        'user': user,
        'full_name': user.full_name,
        'email': user.email,
        'phone_number': user.phone_number,
        'aadhar_number': user.aadhar_number,
        'official_id': profile.official_id,
        'department': profile.department,
        'user_type': 'Official',
    }
    return render(request, 'officialdashboard.html', context)
