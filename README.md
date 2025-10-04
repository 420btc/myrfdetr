# 🎯 RF-DETR Python Project

Proyecto completo de detección de objetos usando **RF-DETR** (Real-time DEtection TRansformer) con soporte para webcam e imágenes estáticas.

## 🚀 Características

- ✅ **Detección en tiempo real** con webcam
- ✅ **Detección en imágenes** estáticas y URLs
- ✅ **Procesamiento en lote** de múltiples imágenes
- ✅ **Múltiples modelos** RF-DETR (Nano, Small, Medium, Large)
- ✅ **Interfaz de línea de comandos** fácil de usar
- ✅ **Visualización** con anotaciones automáticas

## 📋 Requisitos del Sistema

- **Python 3.8+**
- **Webcam** (para detección en tiempo real)
- **GPU** recomendada (opcional, pero mejora el rendimiento)

## 🛠️ Instalación

### 1. Clonar o descargar el proyecto
```bash
# Si tienes git instalado
git clone <url-del-repositorio>
cd rfdetr

# O simplemente descarga los archivos en una carpeta
```

### 2. Crear entorno virtual (recomendado)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Instalar dependencias
```bash
pip install -r requirements.txt
```

## 🎮 Uso

### 🎥 Detección en Webcam

#### Uso básico (modelo Nano por defecto)
```bash
python webcam_detection.py
```

#### Opciones avanzadas
```bash
# Usar modelo Medium con umbral personalizado
python webcam_detection.py --model medium --threshold 0.7

# Mostrar FPS y usar cámara específica
python webcam_detection.py --model small --fps --camera 1

# Ver todas las opciones
python webcam_detection.py --help
```

#### Controles durante la ejecución:
- **`q`**: Salir del programa
- **`s`**: Capturar imagen actual

### 🖼️ Detección en Imágenes

#### Imagen local
```bash
python image_detection.py --image "ruta/a/tu/imagen.jpg"
```

#### Imagen desde URL
```bash
python image_detection.py --url "https://ejemplo.com/imagen.jpg"
```

#### Imagen de demostración
```bash
python image_detection.py --demo
```

#### Procesamiento en lote
```bash
# Procesar todas las imágenes de una carpeta
python image_detection.py --batch "ruta/a/carpeta/imagenes" --output "ruta/salida"
```

#### Opciones avanzadas
```bash
# Usar modelo Large con umbral alto
python image_detection.py --image "foto.jpg" --model large --threshold 0.8 --output "resultado.jpg"
```

## 🎯 Modelos Disponibles

| Modelo | Parámetros | Resolución | mAP COCO | Uso Recomendado |
|--------|------------|------------|----------|-----------------|
| **Nano** | 30.5M | 384x384 | 48.4 | 🚀 Dispositivos móviles/edge |
| **Small** | 32.1M | 512x512 | 53.0 | ⚡ Balance velocidad/precisión |
| **Medium** | 33.7M | 576x576 | 54.7 | 🎯 Mejor precisión tiempo real |
| **Large** | 128M | 728x728 | 60.5+ | 🏆 Máxima precisión |

## 📁 Estructura del Proyecto

```
rfdetr/
├── webcam_detection.py    # Script principal para webcam
├── image_detection.py     # Script para imágenes estáticas
├── requirements.txt       # Dependencias del proyecto
└── README.md             # Este archivo
```

## 🔧 Parámetros de Configuración

### Webcam Detection
- `--model`: Modelo a usar (nano, small, medium, large)
- `--threshold`: Umbral de confianza (0.0-1.0)
- `--camera`: Índice de la cámara (0, 1, 2...)
- `--fps`: Mostrar información de FPS

### Image Detection
- `--model`: Modelo a usar (nano, small, medium, large, base)
- `--threshold`: Umbral de confianza (0.0-1.0)
- `--output`: Ruta de salida para imagen anotada
- `--image`: Ruta a imagen local
- `--url`: URL de imagen remota
- `--batch`: Directorio para procesamiento en lote
- `--demo`: Usar imagen de demostración

## 🎨 Clases Detectables

RF-DETR puede detectar **80 clases** del dataset COCO, incluyendo:

**Personas y Animales:**
- person, bicycle, car, motorcycle, airplane, bus, train, truck
- bird, cat, dog, horse, sheep, cow, elephant, bear, zebra, giraffe

**Objetos Cotidianos:**
- backpack, umbrella, handbag, tie, suitcase, frisbee, skis, snowboard
- sports ball, kite, baseball bat, baseball glove, skateboard, surfboard

**Comida:**
- banana, apple, sandwich, orange, broccoli, carrot, hot dog, pizza
- donut, cake

**Y muchas más...**

## 🚀 Ejemplos de Uso

### Ejemplo 1: Detección básica en webcam
```bash
python webcam_detection.py --model nano --fps
```

### Ejemplo 2: Detección de alta precisión en imagen
```bash
python image_detection.py --image "mi_foto.jpg" --model large --threshold 0.9
```

### Ejemplo 3: Procesamiento en lote
```bash
python image_detection.py --batch "fotos/" --output "resultados/" --model medium
```

## 🔍 Solución de Problemas

### Error: "No se pudo abrir la cámara"
- Verifica que tu webcam esté conectada
- Prueba con diferentes índices: `--camera 1` o `--camera 2`
- Cierra otras aplicaciones que puedan estar usando la cámara

### Error: "Módulo 'rfdetr' no encontrado"
```bash
pip install rfdetr
```

### Rendimiento lento
- Usa el modelo **Nano** para mayor velocidad
- Considera usar una GPU si está disponible
- Reduce la resolución de la cámara

### Error de memoria
- Usa el modelo **Nano** en lugar de Large
- Cierra otras aplicaciones que consuman memoria
- Procesa imágenes de menor resolución

## 📊 Rendimiento Esperado

| Modelo | FPS (CPU) | FPS (GPU) | Memoria RAM |
|--------|-----------|-----------|-------------|
| Nano   | 15-25     | 60+       | ~2GB        |
| Small  | 10-20     | 45+       | ~3GB        |
| Medium | 8-15      | 35+       | ~4GB        |
| Large  | 3-8       | 25+       | ~8GB        |

*Los valores pueden variar según el hardware*

## 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Si encuentras bugs o tienes ideas para mejoras:

1. Reporta issues detalladamente
2. Propón nuevas características
3. Envía pull requests

## 📄 Licencia

Este proyecto está bajo la licencia del paquete RF-DETR original.

## 🔗 Enlaces Útiles

- [RF-DETR Official Documentation](https://rfdetr.roboflow.com/)
- [RF-DETR Pre-trained Models](https://rfdetr.roboflow.com/learn/pretrained)
- [Supervision Library](https://supervision.roboflow.com/)

---

**¡Disfruta detectando objetos con RF-DETR! 🎯**