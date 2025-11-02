from django.shortcuts import render, HttpResponse
from .forms import QRCodeForm
import qrcode
from django.conf import settings

def generate_qr_code(request):
    if request.method == "POST":
        form = QRCodeForm(request.POST)
        if form.is_valid():
            rest_name = form.cleaned_data['restaurant_name']
            url = form.cleaned_data['url']

            # Generate QR Code
            qr = qrcode.make(url)   
            file_name = rest_name.replace(" ", "_").lower() + "_menu.png"
            file_path = settings.BASE_DIR / "media" / file_name
            qr.save(file_path)

            # Generate Image URL 
            img_url = settings.MEDIA_URL + file_name
            context = {"rest_name": rest_name,
                       "img_url" : img_url,
                       "file_name" : file_name
                       }
            return render(request, "download_qr.html", context)

    else:
        form = QRCodeForm()
        context = {"form" : form}
        return render(request, "generate_qr_code.html", context)
        