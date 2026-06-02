from django.shortcuts import render

def inicio(request):

    resultado = {}

    if request.method == 'POST':

        numeros_texto = request.POST.get('numeros')

        try:

            numeros = list(map(int, numeros_texto.split()))

            suma = sum(numeros)
            promedio = suma / len(numeros)
            mayor = max(numeros)
            menor = min(numeros)

            pares = list(filter(lambda x: x % 2 == 0, numeros))
            impares = list(filter(lambda x: x % 2 != 0, numeros))

            cuadrados = list(map(lambda x: x**2, numeros))

            mayores_10 = list(filter(lambda x: x > 10, numeros))

            resultado = {
                'numeros': numeros,
                'suma': suma,
                'promedio': promedio,
                'mayor': mayor,
                'menor': menor,
                'pares': pares,
                'impares': impares,
                'cuadrados': cuadrados,
                'mayores_10': mayores_10
            }

        except:

            resultado['error'] = 'Ingrese numeros validos separados por espacios'

    return render(request, 'index.html', resultado)