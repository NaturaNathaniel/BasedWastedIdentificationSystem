from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import WasteScanForm
from .models import WasteScan


# placeholder AI classifier

def classify_waste(image):
    # in real use, pass image to ML model
    return {
        "category": "recyclable",
        "confidence": 0.92,
        "description": "Plastic bottle",
    }


class UploadView(LoginRequiredMixin, View):
    template_name = 'waste_detection/upload.html'

    def get(self, request):
        form = WasteScanForm()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = WasteScanForm(request.POST, request.FILES)
        if form.is_valid():
            scan = form.save(commit=False)
            scan.user = request.user
            # classification placeholder
            result = classify_waste(scan.image)
            scan.category = result['category']
            scan.confidence_score = result['confidence']
            scan.description = result['description']
            scan.save()
            return redirect('waste_detection:result', pk=scan.pk)
        return render(request, self.template_name, {'form': form})


class ResultView(LoginRequiredMixin, View):
    template_name = 'waste_detection/result.html'

    def get(self, request, pk):
        scan = WasteScan.objects.get(pk=pk, user=request.user)
        return render(request, self.template_name, {'scan': scan})
