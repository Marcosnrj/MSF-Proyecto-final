"""
Práctica Final: Modelado y control del sistema nervioso y sensorial aplicado al sistema auditivo.

Departamento de Ingeniería Eléctrica y Electrónica, Ingeniería Biomédica
Tecnológico Nacional de México [TecNM - Tijuana]
Blvd. Alberto Limón Padilla s/n, C.P. 22454, Tijuana, B.C., México

Integrantes del equipo:

1. Bautista Paz Jesus Geovanny
   Número de control: 23212181
   Correo institucional: l23212181@tectijuana.edu.mx

2. Gonzalez Holguin Martin Alonso
   Número de control: l23212198
   Correo institucional: l23212198@tectijuana.edu.mx

1. Marcos Ancelmo Naranjo Rivera
   Número de control: 23212218
   Correo institucional: l23212218@tectijuana.edu.mx

Asignatura: Modelado de Sistemas Fisiológicos
Docente: Dr. Paul Antonio Valle Trujillo; paul.valle@tectijuana.edu.mx

"""
import numpy as np
import math as m
import control as ctrl
import matplotlib.pyplot as plt

# Datos generales de la simulación
x0,t0,tend,dt,w,h = 0,0,0.15,1E-3,10,5
N = round(tend/dt) + 1
t = np.linspace(t0,tend,N)
u = np.ones(N)

def sis(Cd, nombre):
    Ct, Re, Ra, La, Cm  = 52E-9, 60E3, 60E3, 127.6E-3, 290E-9
    num = [Cd]
    den = [Cd*Cm*Ct*La*Re, Cd*Cm*Ct*Ra*Re + Cd*Cm*La + Cm*Ct*La, Cd*Cm*Ra + Cd*Cm*Re + Cd*Ct*Re + Cm*Ct*Ra, Cd + Cm + Ct]
    sys = ctrl.tf(num, den)
    print(f"Función de transferencia {nombre}: {sys}\n")
    return sys

sysControl = sis(342E-9, "Control")
sysCaso = sis(85.5E-9, "Caso")

# Componentes del controlador
kP,kI,kD = 178.521, 36363.0597, 0.21781
Cr = 1E-6
Re = 1/(Cr*kI)
Rr = kP*Re
Ce = kD/Rr
numPID = [Re*Rr*Ce*Cr,Re*Ce+Rr*Cr,1]
denPID = [Re*Cr,0]
PID = ctrl.tf(numPID,denPID)
print(f"Funcion de transferecnia del controlador PID : {PID}\n")

# Sistema de control en lazo cerrado
sysPID = ctrl.feedback(ctrl.series(PID,sysCaso),1,sign = -1)
print(f"Función de transferencia en lazo cerrado: {sysPID}\n")

#Colores 
clr1 = np.array([(118, 196, 87)])/255
clr2 = np.array([(27, 44, 193)])/255
clr3 = np.array([(147, 112, 219)])/255
clr4 = np.array([(221, 113, 113)])/255

# Funciones del sistema en lazo abierto y lazo cerrado
def openloop(t,sys,u):
    _,Vs = ctrl.forced_response(sys,t,u,x0)
    return Vs
    
def closedloop(t,sys,u):
    _,tratamientoPID = ctrl.forced_response(sys,t,u,x0)
    return tratamientoPID

#Respuestas: Simulaciones numéricas
Control = openloop(t,sysControl,u)
Caso = openloop(t,sysCaso,u)
Tratamiento = closedloop(t,sysPID,Control)
fg = plt.figure()
fg.set_size_inches(w,h)
plt.rcParams['font.size'] = 11
plt.rcParams['font.family'] = 'serif'
plt.rcParams['font.serif'] = ['Times New Roman']
plt.plot(t,u,'-',linewidth=1.5,color=clr1,label='Ve(t)')
plt.plot(t,Control,'-',linewidth=1.5,color=clr2,label='Vs(t): Control')
plt.plot(t,Caso,'--',linewidth=1.5,color=clr3,label='Vs(t): Caso')
plt.plot(t,Tratamiento,'--',linewidth=1.5,color=clr4,label='Vs(t): Tratamiento PID')
plt.xlim(0,0.15); plt.xticks(np.arange(0,0.16,0.01))
plt.ylim(0,1.2); plt.yticks(np.arange(0,1.2,0.1))
plt.xlabel('t [s]')
plt.ylabel('Ve(t) [V]')
plt.legend(bbox_to_anchor=(0.5,-0.25),loc='center',ncol=4,frameon=False)
plt.show()
fg.savefig('ProyectoFinal_python.pdf',bbox_inches='tight')