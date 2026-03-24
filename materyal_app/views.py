from django.shortcuts import render, redirect
from .models import DersMateryali
from .forms import MateryalForm

# Yükleme Formu Görünümü
def materyal_yukle(request):
    if request.method == 'POST':
        # Dosyalar request.FILES ile alınır!
        form = MateryalForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('materyal_listesi') # Başarılıysa listeye yönlendir
    else:
        form = MateryalForm()
        
    return render(request, 'materyal_app/yukle.html', {'form': form})

# Listeleme Görünümü
def materyal_listesi(request):
    materyaller = DersMateryali.objects.all().order_by('-yuklenme_tarihi')
    return render(request, 'materyal_app/liste.html', {'materyaller': materyaller})