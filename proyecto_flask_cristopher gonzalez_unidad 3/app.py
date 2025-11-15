from flask import Flask, render_template, request

app = Flask(__name__)

# Página principal
@app.route('/')
def home():
    return render_template('index.html')

# Ejercicio 1 - Calculadora de notas 
@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    # Si envían el formulario
    if request.method == 'POST':
        # Obtener datos del formulario 
        nota1 = float(request.form['n1'])
        nota2 = float(request.form['n2'])
        nota3 = float(request.form['n3'])
        asistencia = float(request.form['asist'])
        
        # Calcular promedio de las 3 notas
        promedio = (nota1 + nota2 + nota3) / 3
        
        # Verificar condiciones 
        if promedio >= 40 and asistencia >= 75:
            estado = "Aprobado"
            color = "verde"
        else:
            estado = "Reprobado"  
            color = "rojo"
        
        # Enviar resultados a la página
        return render_template('ejercicio1.html', 
                             prom=round(promedio, 2),
                             asist=asistencia,
                             estado=estado,
                             color=color)
    
    # Si es GET, mostrar formulario vacío
    return render_template('ejercicio1.html')

# Ejercicio 2 - Comparar 3 nombres 
@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    if request.method == 'POST':
        # Obtener 3 nombres 
        nombre1 = request.form['n1']
        nombre2 = request.form['n2']
        nombre3 = request.form['n3']
        
        # Determinar cuál nombre tiene más caracteres
        nombres = [(nombre1, len(nombre1)), (nombre2, len(nombre2)), (nombre3, len(nombre3))]
        nombres.sort(key=lambda x: x[1], reverse=True)
        
        # El nombre con más caracteres es el primero en la lista ordenada
        nombre_mayor = nombres[0][0]
        caracteres = nombres[0][1]
        
        # Enviar resultados
        return render_template('ejercicio2.html', 
                             nombre_mayor=nombre_mayor,
                             caracteres=caracteres,
                             n1=nombre1, n2=nombre2, n3=nombre3)
    
    return render_template('ejercicio2.html')

# Ejecutar la aplicación
if __name__ == '__main__':
    app.run(debug=True, port=5000)