#!/usr/bin/env python3
"""
RF-DETR Webcam Detection
Detección de objetos en tiempo real usando webcam con RF-DETR
"""

import cv2
import supervision as sv
from rfdetr import RFDETRBase
from rfdetr.util.coco_classes import COCO_CLASSES
import argparse
import time

def main():
    # Configurar argumentos de línea de comandos
    parser = argparse.ArgumentParser(description='RF-DETR Webcam Detection')
    parser.add_argument('--model', type=str, default='nano', 
                       choices=['nano', 'small', 'medium', 'large'],
                       help='Modelo RF-DETR a usar (default: nano)')
    parser.add_argument('--threshold', type=float, default=0.5,
                       help='Umbral de confianza (default: 0.5)')
    parser.add_argument('--camera', type=int, default=0,
                       help='Índice de la cámara (default: 0)')
    parser.add_argument('--fps', action='store_true',
                       help='Mostrar FPS en pantalla')
    
    args = parser.parse_args()
    
    # Inicializar el modelo según la selección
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
    else:  # large
        from rfdetr import RFDETRLarge
        model = RFDETRLarge()
    
    print(f"✅ Modelo {args.model.upper()} cargado exitosamente")
    
    # Configurar anotadores de supervision
    box_annotator = sv.BoxAnnotator(
        color=sv.ColorPalette.ROBOFLOW,
        thickness=2
    )
    label_annotator = sv.LabelAnnotator(
        color=sv.ColorPalette.ROBOFLOW,
        text_thickness=1,
        text_scale=0.5
    )
    
    # Inicializar captura de video
    print(f"📹 Conectando a la cámara {args.camera}...")
    cap = cv2.VideoCapture(args.camera)
    
    if not cap.isOpened():
        print(f"❌ Error: No se pudo abrir la cámara {args.camera}")
        return
    
    # Configurar resolución (opcional)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
    
    print("🎯 Detección iniciada. Presiona 'q' para salir, 's' para capturar imagen")
    
    # Variables para FPS
    fps_counter = 0
    start_time = time.time()
    
    try:
        while True:
            success, frame = cap.read()
            if not success:
                print("❌ Error al leer frame de la cámara")
                break
            
            # Realizar detección (convertir BGR a RGB y hacer copia para evitar stride negativo)
            frame_start = time.time()
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            detections = model.predict(rgb_frame, threshold=args.threshold)
            inference_time = time.time() - frame_start
            
            # Crear etiquetas con clase y confianza
            labels = [
                f"{COCO_CLASSES[class_id]} {confidence:.2f}"
                for class_id, confidence
                in zip(detections.class_id, detections.confidence)
            ]
            
            # Anotar frame
            annotated_frame = frame.copy()
            annotated_frame = box_annotator.annotate(annotated_frame, detections)
            annotated_frame = label_annotator.annotate(annotated_frame, detections, labels)
            
            # Mostrar información en pantalla
            info_text = f"Modelo: RF-DETR {args.model.upper()} | Objetos: {len(detections)}"
            cv2.putText(annotated_frame, info_text, (10, 30), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            if args.fps:
                fps_counter += 1
                elapsed = time.time() - start_time
                if elapsed >= 1.0:
                    fps = fps_counter / elapsed
                    fps_counter = 0
                    start_time = time.time()
                else:
                    fps = fps_counter / elapsed if elapsed > 0 else 0
                
                fps_text = f"FPS: {fps:.1f} | Inferencia: {inference_time*1000:.1f}ms"
                cv2.putText(annotated_frame, fps_text, (10, 60), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)
            
            # Mostrar controles
            controls_text = "Controles: 'q' = Salir | 's' = Capturar"
            cv2.putText(annotated_frame, controls_text, (10, annotated_frame.shape[0] - 20), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Mostrar frame
            cv2.imshow("RF-DETR Webcam Detection", annotated_frame)
            
            # Manejar teclas
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                print("👋 Saliendo...")
                break
            elif key == ord('s'):
                # Capturar imagen
                timestamp = int(time.time())
                filename = f"capture_{timestamp}.jpg"
                cv2.imwrite(filename, annotated_frame)
                print(f"📸 Imagen guardada: {filename}")
    
    except KeyboardInterrupt:
        print("\n⚠️ Interrupción del usuario")
    
    finally:
        # Limpiar recursos
        cap.release()
        cv2.destroyAllWindows()
        print("🧹 Recursos liberados")

if __name__ == "__main__":
    main()