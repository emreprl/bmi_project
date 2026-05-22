from django.shortcuts import render
from .models import BMIRecord

def bereken_bmi(request):
    resultaat = None
    categorie = None

    if request.method == 'POST':
        gewicht = float(request.POST['gewicht'])
        lengte = float(request.POST['lengte'])

        lengte_m = lengte / 100
        bmi = gewicht / (lengte_m ** 2)
        bmi = round(bmi, 2)

        if bmi < 18.5:
            categorie = "Ondergewicht"
        elif bmi < 25:
            categorie = "Normaal gewicht"
        elif bmi < 30:
            categorie = "Overgewicht"
        else:
            categorie = "Obesitas"

        BMIRecord.objects.create(
            gewicht=gewicht,
            lengte=lengte,
            bmi=bmi,
            categorie=categorie
        )

        resultaat = bmi

    return render(request, 'bmi_app/index.html', {
        'bmi': resultaat,
        'categorie': categorie
    })