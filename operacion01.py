# sistema_monitoreo_temperatura.py
import numpy as np
import matplotlib.pyplot as plt
import cv2
import pandas as pd
import time
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

class SistemaMonitoreoTemperatura:
    def __init__(self):
        self.temperaturas = []
        self.tiempos = []
        self.alertas = []
        self.limite_temperatura = 25.0
        
    def simular_sensor_temperatura(self, horas=24):
        """Simula datos de temperatura para un almacén"""
        print("🔍 Iniciando simulación de sensor de temperatura...")
        
        # Simulación con tendencia más realista
        np.random.seed(42)
        base_temp = 18
        variacion_diurna = 8 * np.sin(np.linspace(0, 2*np.pi, horas))
        ruido = np.random.normal(0, 1.5, horas)
        
        temperaturas_simuladas = base_temp + variacion_diurna + ruido
        
        for i, temp in enumerate(temperaturas_simuladas):
            self.temperaturas.append(temp)
            self.tiempos.append(i)
            
            # Detectar alertas
            if temp > self.limite_temperatura:
                alerta = {
                    'tiempo': i,
                    'temperatura': temp,
                    'mensaje': f'ALERTA: Temperatura crítica {temp:.1f}°C',
                    'nivel': 'ALTO'
                }
                self.alertas.append(alerta)
                print(f"🚨 {alerta['mensaje']}")
            elif temp > self.limite_temperatura - 2:
                print(f"⚠️  Advertencia: Temperatura elevada {temp:.1f}°C")
            else:
                print(f"✅ Temperatura normal: {temp:.1f}°C")
                
            time.sleep(0.1)  # Simular tiempo real
            
        return temperaturas_simuladas
    
    def visualizar_datos_opencv(self):
        """Visualización en tiempo real usando OpenCV"""
        print("🎨 Iniciando visualización con OpenCV...")
        
        # Crear ventana
        cv2.namedWindow('Monitoreo de Temperatura - Almacén', cv2.WINDOW_NORMAL)
        
        for i, temp in enumerate(self.temperaturas):
            # Crear imagen en blanco
            img = np.ones((400, 600, 3), dtype=np.uint8) * 255
            
            # Configurar colores según temperatura
            if temp > self.limite_temperatura:
                color = (0, 0, 255)  # Rojo
                estado = "CRITICO"
            elif temp > self.limite_temperatura - 2:
                color = (0, 165, 255)  # Naranja
                estado = "ALERTA"
            else:
                color = (0, 128, 0)  # Verde
                estado = "NORMAL"
            
            # Título
            cv2.putText(img, 'SISTEMA DE MONITOREO DE TEMPERATURA', 
                       (50, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 0), 2)
            
            # Temperatura actual
            cv2.putText(img, f'Temperatura Actual: {temp:.1f}°C', 
                       (50, 80), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
            
            # Estado
            cv2.putText(img, f'Estado: {estado}', 
                       (50, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)
            
            # Límite
            cv2.putText(img, f'Límite Seguro: {self.limite_temperatura}°C', 
                       (50, 160), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 1)
            
            # Barra de temperatura
            bar_width = int((temp / 40) * 500)  # Escala hasta 40°C
            cv2.rectangle(img, (50, 200), (550, 230), (200, 200, 200), -1)
            cv2.rectangle(img, (50, 200), (50 + bar_width, 230), color, -1)
            
            # Marcas en la barra
            cv2.putText(img, '0°C', (45, 250), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1)
            cv2.putText(img, '40°C', (530, 250), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,0,0), 1)
            cv2.line(img, (50 + int((self.limite_temperatura/40)*500), 190), 
                    (50 + int((self.limite_temperatura/40)*500), 235), (0,0,255), 2)
            
            # Historial reciente
            cv2.putText(img, 'Historial Reciente:', (50, 290), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,0,0), 1)
            
            start_idx = max(0, i-4)
            for j, hist_temp in enumerate(self.temperaturas[start_idx:i+1]):
                y_pos = 320 + j * 25
                hist_color = (0, 0, 255) if hist_temp > self.limite_temperatura else (0, 128, 0)
                cv2.putText(img, f'{start_idx + j}h: {hist_temp:.1f}°C', 
                           (70, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.5, hist_color, 1)
            
            # Mostrar imagen
            cv2.imshow('Monitoreo de Temperatura - Almacén', img)
            
            # Esperar y verificar si se presiona 'q' para salir
            if cv2.waitKey(100) & 0xFF == ord('q'):
                break
        
        cv2.destroyAllWindows()
    
    def generar_graficos_analisis(self):
        """Genera gráficos de análisis con matplotlib"""
        print("📊 Generando gráficos de análisis...")
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # Gráfico 1: Evolución temporal
        ax1.plot(self.tiempos, self.temperaturas, 'b-', label='Temperatura', linewidth=2)
        ax1.axhline(y=self.limite_temperatura, color='r', linestyle='--', 
                   label=f'Límite ({self.limite_temperatura}°C)')
        ax1.fill_between(self.tiempos, self.temperaturas, self.limite_temperatura, 
                        where=np.array(self.temperaturas) > self.limite_temperatura, 
                        color='red', alpha=0.3, label='Zona crítica')
        ax1.set_xlabel('Tiempo (horas)')
        ax1.set_ylabel('Temperatura (°C)')
        ax1.set_title('Evolución de la Temperatura en el Almacén')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Gráfico 2: Histograma
        ax2.hist(self.temperaturas, bins=10, color='skyblue', edgecolor='black', alpha=0.7)
        ax2.axvline(self.limite_temperatura, color='red', linestyle='--', 
                   label=f'Límite {self.limite_temperatura}°C')
        ax2.set_xlabel('Temperatura (°C)')
        ax2.set_ylabel('Frecuencia')
        ax2.set_title('Distribución de Temperaturas')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Gráfico 3: Diagrama de caja
        ax3.boxplot(self.temperaturas, vert=True, patch_artist=True,
                   boxprops=dict(facecolor='lightgreen', color='darkgreen'),
                   medianprops=dict(color='red'))
        ax3.set_ylabel('Temperatura (°C)')
        ax3.set_title('Diagrama de Caja - Temperaturas')
        ax3.grid(True, alpha=0.3)
        
        # Gráfico 4: Alertas
        alertas_tiempo = [alerta['tiempo'] for alerta in self.alertas]
        alertas_temp = [alerta['temperatura'] for alerta in self.alertas]
        
        ax4.scatter(alertas_tiempo, alertas_temp, color='red', s=50, 
                   zorder=5, label='Alertas críticas')
        ax4.plot(self.tiempos, self.temperaturas, 'gray', alpha=0.5, label='Temperatura')
        ax4.axhline(y=self.limite_temperatura, color='r', linestyle='--')
        ax4.set_xlabel('Tiempo (horas)')
        ax4.set_ylabel('Temperatura (°C)')
        ax4.set_title('Puntos de Alerta Crítica')
        ax4.legend()
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.savefig('analisis_temperatura_almacen.png', dpi=300, bbox_inches='tight')
        plt.show()
    
    def generar_reporte(self):
        """Genera reporte completo del sistema"""
        print("📋 Generando reporte del sistema...")
        
        temp_array = np.array(self.temperaturas)
        alertas_count = len(self.alertas)
        
        print("\n" + "="*50)
        print("REPORTE FINAL DEL SISTEMA DE MONITOREO")
        print("="*50)
        print(f"📊 Total de mediciones: {len(self.temperaturas)}")
        print(f"🔥 Temperatura máxima: {temp_array.max():.2f}°C")
        print(f"❄️  Temperatura mínima: {temp_array.min():.2f}°C")
        print(f"📈 Temperatura promedio: {temp_array.mean():.2f}°C")
        print(f"🚨 Alertas críticas registradas: {alertas_count}")
        print(f"⏱️  Porcentaje de tiempo en alerta: {(alertas_count/len(self.temperaturas))*100:.1f}%")
        
        if alertas_count > 0:
            print("\n📅 HISTORIAL DE ALERTAS:")
            for i, alerta in enumerate(self.alertas[-5:]):  # Últimas 5 alertas
                print(f"   {i+1}. Hora {alerta['tiempo']}: {alerta['temperatura']:.1f}°C")

# Ejecutar el sistema de monitoreo
if __name__ == "__main__":
    sistema = SistemaMonitoreoTemperatura()
    
    # Paso 1: Simular datos del sensor
    temperaturas = sistema.simular_sensor_temperatura(horas=24)
    
    # Paso 2: Visualización en tiempo real con OpenCV
    sistema.visualizar_datos_opencv()
    
    # Paso 3: Análisis y gráficos
    sistema.generar_graficos_analisis()
    
    # Paso 4: Reporte final
    sistema.generar_reporte()