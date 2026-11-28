"""
Práctica: Sistema respiratorio y EPOC por bronquitis crónica

Departamento de Ingeniería Eléctrica y Electrónica, Ingeniería Biomédica
Tecnológico Nacional de México [TecNM - Tijuana]
Blvd. Alberto Limón Padilla s/n, C.P. 22454, Tijuana, B.C., México

Alumnas: 
    Nicole Arredondo Arévalo
        Número de control: 23212179
        Correo institucional: l23212179@tectijuana.edu.mx
    Carolina Gamez Flores
        Número de control: 23212193
        Correo institucional: l23212193@tectijuana.edu.mx
    Judith Valeria Soriano Angeles
        Número de control: 23212231
        Correo institucional: l23212231@tectijuana.edu.mx

Asignatura: Modelado de Sistemas Fisiológicos
Docente: Dr. Paul Antonio Valle Trujillo; paul.valle@tectijuana.edu.mx
"""
import numpy as np
import math as m
import matplotlib.pyplot as plt
from scipy import signal
import control as ctrl
import pandas as pd

# Datos de la simulación
x0,t0,tend,dt,w,h = 0,0,10,1E-3,7,3.5
N_muestras = round((tend-t0)/dt)+1 # Número de muestras
t = np.linspace(t0,tend,N_muestras) # Vector de tiempo

# Señal cuadrada
u2 = np.zeros(N_muestras); u2[round(1/dt):round(2/dt)] = 1
u = u2[:, np.newaxis]

signals = ["Control y caso"] # Nombre de la señal

# Función de transferencia de control: (0.25s^2 + s + 1) / (0.05s^3 + 0.35s^2 + s + 1)
numControl = [0.25, 1.0, 1.0]
denControl = [0.05, 0.35, 1.0, 1.0]
sysControl = ctrl.tf(numControl, denControl)
polosControl = np.roots(denControl)
print(f"Función de transferencia del control: {sysControl}")
print(f"Polos del sistema control: {', '.join([f'L{idx+1} = {p:.3e}' for idx, p in enumerate(polosControl)])}\n")

# Función de transferencia de caso: (4s^2 + 4s + 1) / (3s^3 + 5.5s^2 + 4s + 1)
numCaso = [4.0, 4.0, 1.0]
denCaso = [3.0, 5.5, 4.0, 1.0]
sysCaso = ctrl.tf(numCaso, denCaso)
polosCaso = np.roots(denCaso)
print(f"Función de transferencia del caso: {sysCaso}")
print(f"Polos del sistema caso: {', '.join([f'L{idx+1} = {p:.3e}' for idx, p in enumerate(polosCaso)])}\n")

# Error en estado estacionario
essControl = 1 - ctrl.dcgain(sysControl)
essCaso = 1 - ctrl.dcgain(sysCaso)
print(f"Error estacionario del control: {essControl:.6f}")
print(f"Error estacionario del caso: {essCaso:.6f}")
print(f"Diferencia final entre control y caso: {essCaso - essControl:.6f}\n")

# Controlador PID con filtro derivativo (coeficiente de filtro N_filtro) para evitar picos en flancos
def controlador_pid(kP, kI, kD, sys, N_filtro=50.0):
    numPID = [kP + kD * N_filtro, kI + kP * N_filtro, kI * N_filtro]
    denPID = [1.0, N_filtro, 0.0]
    PID = ctrl.tf(numPID, denPID)
    sysPID = ctrl.feedback(ctrl.series(PID, sys), 1, sign=-1)
    return sysPID

kP = 958.373770
kI = 226785.159192
kD = 0.135853

casoPID = controlador_pid(kP, kI, kD, sysCaso, N_filtro=50.0)
print(f"Función de transferencia del sistema respiratorio en lazo cerrado (PID): {casoPID}\n")

# Funciones del sistema en lazo abierto y cerrado
def openloop(t,sys,entrada):
    _,PAu = ctrl.forced_response(sys,t,entrada,x0)
    return PAu

def closedloop(t,sysPID,entrada):
    _,PIDu = ctrl.forced_response(sysPID,t,entrada,x0)
    return PIDu

# Colores
clr1 = np.array([43, 71, 137])/255; #azul
clr2 = np.array([16, 177, 131])/255; #verde oscuro
clr3 = np.array([160, 203, 117])/255; #verde claro
clr4 = np.array([227, 109, 155])/255; #rosa

# Respuestas: Simulación numérica (1 gráfica: cuadrada)
for i in range(0,1):
    Fsx = openloop(t,sysControl,u[:,i])
    Fsy = openloop(t,sysCaso,u[:,i])
    PIDu = closedloop(t,casoPID,u[:,i])

    fg = plt.figure(i+1)
    fg.set_size_inches(w,h)
    plt.rcParams['font.size'] = 11
    plt.rcParams['font.family'] = 'serif'
    plt.rcParams['font.serif'] = 'Times New Roman'

    plt.plot(t,u[:,i],'-',linewidth=0.7,color=clr1,label='Ve(t): Entrada')
    plt.plot(t,Fsx,'-',linewidth=1,color=clr4,label='Vs(t): Control')
    plt.plot(t,Fsy,'-',linewidth=1,color=clr2,label='Vs(t): Caso')
    plt.plot(t,PIDu,'--',linewidth=1,color=clr3,label='PID(t)')

    plt.xlim(0,10); plt.xticks(np.arange(0,11,1))
    plt.ylim(-0.2,1.2); plt.yticks(np.arange(-0.2,1.3,0.2))
    plt.xlabel('t [s]')
    plt.ylabel('Vs(t) [V]')
    plt.legend(bbox_to_anchor=(0.5,-0.25),loc='center',ncol=4,frameon=False)
    fg.savefig(signals[i]+'_python.pdf',bbox_inches='tight')
    plt.show()