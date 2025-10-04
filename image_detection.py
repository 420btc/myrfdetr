#!/usr/bin/env python3
"""
RF-DETR Image Detection
Detección de objetos en imágenes estáticas usando RF-DETR
"""

import os
import argparse
import supervision as sv
from rfdetr import RFDETRBase
from rfdetr.util.coco_classes import COCO_CLASSES
from PIL import Image
import requests
from io import BytesIO

def detect_from_url(url, model, threshold=0.5, output_path=None):
    """Detectar objetos desde una URL de imagen"""
    print(f"📥 Descargando imagen desde: {url}")
    
    try:
        response = requests.get(url)
        response.raise_for_status()
        image = Image.open(BytesIO(response.content))
    except Exception as e:
        print(f"❌ Error al descargar imagen: {e}")
        return None
    
    return detect_objects(image, model, threshold, output_path, f"url_detection.jpg")

def detect_from_file(image_path, model, threshold=0.5, output_path=None):
    """Detectar objetos desde un archivo local"""
    if not os.path.exists(image_path):
        print(f"❌ Error: El archivo {image_path} no existe")
        return None
    
    print(f"📂 Cargando imagen: {image_path}")
    
    try:
        image = Image.open(image_path)
    except Exception as e:
        print(f"❌ Error al cargar imagen: {e}")
        return None
    
    # Generar nombre de salida basado en el archivo original
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    output_name = f"{base_name}_detected.jpg"
    
    return detect_objects(image, model, threshold, output_path, output_name)

def detect_objects(image, model, threshold, output_path, default_name):
    """Función principal de detección"""
    print("🔍 Realizando detección...")
    
    # Realizar predicción
    predictions = model.infer(image, confidence=threshold)[0]
    detections = sv.Detections.from_inference(predictions)
    
    print(f"✅ Detectados {len(detections)} objetos")
    
    # Crear etiquetas
    labels = [prediction.class_name for prediction in predictions.predictions]
    
    # Mostrar resultados detallados
    if len(detections) > 0:
        print("\n📊 Objetos detectados:")
        for i, (class_id, confidence) in enumerate(zip(detections.class_id, detections.confidence)):
            class_name = COCO_CLASSES[class_id]
            print(f"  {i+1}. {class_name}: {confidence:.2f}")
    else:
        print("🔍 No se detectaron objetos con el umbral especificado")
    
    # Anotar imagen
    annotated_image = image.copy()
    box_annotator = sv.BoxAnnotator(color=sv.ColorPalette.ROBOFLOW, thickness=3)
    label_annotator = sv.LabelAnnotator(color=sv.ColorPalette.ROBOFLOW, text_scale=0.8)
    
    annotated_image = box_annotator.annotate(annotated_image, detections)
    annotated_image = label_annotator.annotate(annotated_image, detections, labels)
    
    # Guardar imagen anotada
    if output_path:
        if os.path.isdir(output_path):
            save_path = os.path.join(output_path, default_name)
        else:
            save_path = output_path
    else:
        save_path = default_name
    
    annotated_image.save(save_path)
    print(f"💾 Imagen guardada: {save_path}")
    
    return detections, save_path

def batch_detection(input_dir, model, threshold=0.5, output_dir=None):
    """Detección en lote para múltiples imágenes"""
    if not os.path.exists(input_dir):
        print(f"❌ Error: El directorio {input_dir} no existe")
        return
    
    # Extensiones de imagen soportadas
    supported_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
    
    # Encontrar todas las imágenes
    image_files = []
    for file in os.listdir(input_dir):
        if os.path.splitext(file.lower())[1] in supported_extensions:
            image_files.append(os.path.join(input_dir, file))
    
    if not image_files:
        print(f"❌ No se encontraron imágenes en {input_dir}")
        return
    
    print(f"📁 Procesando {len(image_files)} imágenes...")
    
    # Crear directorio de salida si no existe
    if output_dir and not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    results = []
    for i, image_path in enumerate(image_files, 1):
        print(f"\n[{i}/{len(image_files)}] Procesando: {os.path.basename(image_path)}")
        
        detections, save_path = detect_from_file(
            image_path, model, threshold, 
            output_dir if output_dir else os.path.dirname(image_path)
        )
        
        if detections is not None:
            results.append({
                'file': image_path,
                'detections': len(detections),
                'output': save_path
            })
    
    # Resumen final
    print(f"\n📈 Resumen del procesamiento en lote:")
    print(f"  Imágenes procesadas: {len(results)}")
    total_detections = sum(r['detections'] for r in results)
    print(f"  Total de objetos detectados: {total_detections}")

def main():
    parser = argparse.ArgumentParser(description='RF-DETR Image Detection')
    parser.add_argument('--model', type=str, default='base',
                       choices=['nano', 'small', 'medium', 'large', 'base'],
                       help='Modelo RF-DETR a usar (default: base)')
    parser.add_argument('--threshold', type=float, default=0.5,
                       help='Umbral de confianza (default: 0.5)')
    parser.add_argument('--output', type=str,
                       help='Ruta de salida para la imagen anotada')
    
    # Opciones de entrada (mutuamente excluyentes)
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument('--image', type=str,
                           help='Ruta a la imagen local')
    input_group.add_argument('--url', type=str,
                           help='URL de la imagen')
    input_group.add_argument('--batch', type=str,
                           help='Directorio con múltiples imágenes')
    input_group.add_argument('--demo', action='store_true',
                           help='Usar imagen de demostración')
    
    args = parser.parse_args()
    
    # Inicializar modelo
    print(f"🚀 Inicializando RF-DETR {args.model.upper()}...")
    
    if args.model == 'nano':
        from rfdetr import RFDETRNano
        model = RFDETRNano()
    elif args.model == 'small':
        from rfdetr import RFDETRSmall
        model = RFDETRSmall()
    elif args.model == 'medium':
        from rfdetr import RFDETRMedium
        model = RFDETRMedium()
    elif args.model == 'large':
        from rfdetr import RFDETRLarge
        model = RFDETRLarge()
    else:  # base
        model = RFDETRBase()
    
    print(f"✅ Modelo {args.model.upper()} cargado exitosamente")
    
    # Procesar según el tipo de entrada
    if args.demo:
        # Usar imagen de demostración
        demo_url = "https://media.roboflow.com/dog.jpeg"
        detect_from_url(demo_url, model, args.threshold, args.output)
    
    elif args.url:
        detect_from_url(args.url, model, args.threshold, args.output)
    
    elif args.image:
        detect_from_file(args.image, model, args.threshold, args.output)
    
    elif args.batch:
        batch_detection(args.batch, model, args.threshold, args.output)

if __name__ == "__main__":
    main()