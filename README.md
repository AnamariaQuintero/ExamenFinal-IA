**Examen Final IA – Detección de Objetos**

Anamaria Quintero
0192240

**Descripción del Proyecto**
Este proyecto consiste en el desarrollo de un sistema de detección de objetos utilizando técnicas de Visión por Computador e Inteligencia Artificial mediante el modelo YOLOv8.

El objetivo principal es detectar automáticamente dos categorías de objetos entrenadas con un dataset propio:

Kuromi
Volqueta

Para lograrlo, se realizó la recolección de imágenes, el etiquetado de los objetos en formato YOLO, el entrenamiento del modelo, la evaluación mediante métricas de desempeño y finalmente la implementación de una aplicación funcional de detección en tiempo real utilizando OpenCV.

**Categorías Detectadas**
El modelo fue entrenado para detectar las siguientes categorías:

0 Kuromi
1 Volqueta

**Dataset Utilizado**
Se construyó un dataset propio compuesto por imágenes de las categorías seleccionadas.

Todas las imágenes fueron etiquetadas manualmente utilizando el formato compatible con YOLO.

## Imágenes
Entrenamiento (Train)	133
Validación (Valid)	66
Prueba (Test)	22
Total	221
## Distribución
60% Entrenamiento
29% Validación
10% Prueba

La diversidad de imágenes permitió entrenar un modelo robusto capaz de reconocer los objetos desde diferentes posiciones, ángulos y condiciones de iluminación.

**Modelo Utilizado**
Para el desarrollo del proyecto se utilizó: YOLOv8n (YOLO Version 8 Nano)

YOLO (You Only Look Once) es una arquitectura de detección de objetos que realiza la identificación y localización de objetos en una sola pasada sobre la imagen, permitiendo obtener resultados rápidos y precisos en tiempo real.

La versión YOLOv8n fue seleccionada por ser una versión ligera y eficiente, ideal para aplicaciones en tiempo real.

**Entrenamiento del Modelo**
Parámetros utilizados:

Epochs: 25
Batch Size: 8
Image Size: 640 x 640

## Explicación de los Parámetros
-- Epochs: Representa la cantidad de veces que el modelo recorre completamente el dataset durante el entrenamiento.

-- Batch Size: Cantidad de imágenes procesadas simultáneamente antes de actualizar los pesos de la red neuronal.

-- Image Size: Resolución utilizada para procesar las imágenes durante el entrenamiento.

**Evidencias del Entrenamiento**

Se incluyeron las capturas obtenidas durante el proceso de entrenamiento:

Las diferentes epocas
Curvas de entrenamiento (results.png)
Matriz de confusión (confusion_matrix.png)
Resultados de validación
Capturas de detección en tiempo real

Estas evidencias permiten verificar el comportamiento y desempeño del modelo durante el entrenamiento y evaluación.

Las evidencias se pueden encontrar en la carpeta llamada **evidencias**

**Métricas Obtenidas**
Después del entrenamiento se obtuvieron los siguientes resultados:

Precision: 98.27%
Recall: 100%
mAP@50: 98.70%
mAP@50-95: 95.01%

## Explicación de las Métricas
-- Precision: La métrica Precision mide qué porcentaje de las detecciones realizadas por el modelo fueron correctas.
Fórmula: Precision = TP / (TP + FP)
Donde:
TP = Verdaderos Positivos
FP = Falsos Positivos

Un valor de 98.27% indica que prácticamente todas las detecciones realizadas por el modelo corresponden correctamente a los objetos entrenados.

-- Recall: La métrica Recall mide la capacidad del modelo para encontrar todos los objetos presentes en las imágenes.
Fórmula: Recall = TP / (TP + FN)
Donde:
TP = Verdaderos Positivos
FN = Falsos Negativos

El valor obtenido fue de 100%, lo que indica que el modelo detectó la totalidad de los objetos presentes en el conjunto de evaluación.

-- mAP@50: El mAP@50 (Mean Average Precision) evalúa la precisión promedio utilizando un umbral de IoU (Intersection over Union) del 50%.
Resultado obtenido: 98.70%
Este valor indica un excelente desempeño en la localización y clasificación de los objetos.

-- mAP@50-95: El mAP@50-95 es una métrica más estricta que evalúa el rendimiento del modelo utilizando múltiples niveles de IoU entre 50% y 95%.
Resultado obtenido: 95.01%
Este resultado demuestra una alta calidad en la detección y localización precisa de los objetos.

**Arquitectura Implementada**
YOLOv8 está compuesto por tres módulos principales:

-- Backbone: Extrae características importantes de las imágenes de entrada.

-- Neck: Combina información proveniente de diferentes escalas para mejorar la detección de objetos.

-- Head: Genera las predicciones finales de:
    Clase del objeto.
    Ubicación del objeto.
    Nivel de confianza.

Esta arquitectura permite realizar detección de objetos en tiempo real con alta precisión.

**Implementación de la Aplicación**
La aplicación fue desarrollada utilizando Python, OpenCV y YOLOv8.

El sistema realiza detección de objetos en tiempo real mediante la cámara web del computador.

Flujo de Funcionamiento
    Captura de video desde la cámara.
    Procesamiento de cada fotograma.
    Ejecución del modelo YOLOv8.
    Detección de objetos.
    Visualización de los resultados mediante Bounding Boxes.

Las detecciones muestran:
    Nombre de la categoría.
    Nivel de confianza.
    Cuadro delimitador (Bounding Box).

**Instrucciones de Instalación**
Clonar el repositorio
git clone https://github.com/AnamariaQuintero/ExamenFinal-IA.git 
Instalar dependencias
pip install -r requirements.txt

**Ejecución del Sistema**

Ejecutar el siguiente comando: python camara.py

La aplicación abrirá la cámara web y realizará la detección de objetos en tiempo real utilizando el modelo entrenado.

**Archivos Importantes**

camara.py: Aplicación principal de detección en tiempo real
train.py: Script de entrenamiento
data.yaml: Configuración del dataset
requirements.txt: Dependencias del proyecto
best.pt:	Mejor modelo entrenado
yolov8n.pt:	Modelo base utilizado para entrenamiento

**Conclusiones**

Se construyó exitosamente un dataset propio con 221 imágenes.
Se realizó el etiquetado manual utilizando el formato YOLO.
Se entrenó un modelo YOLOv8n para detectar las categorías Kuromi y Volqueta.
El modelo obtuvo resultados sobresalientes con una precisión del 98.27% y un Recall del 100%.
Se implementó una aplicación funcional de detección en tiempo real utilizando OpenCV.
El proyecto permitió aplicar todas las etapas del desarrollo de un sistema de visión por computador: recolección de datos, entrenamiento, evaluación e implementación.