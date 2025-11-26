#pwm_por_hardware

titulo = '''
############################
este programa usa el gpio13
que corresponde al pin33 
importa lgpio
maneja el pwm por hardware

ojo que al cortar el programa el gpio puede quedar en cualquiera
############################
'''
from time import sleep
import lgpio

p=0
a=0
delay=0.2
h=lgpio.gpiochip_open(0)#abrir el chip
lgpio.gpio_claim_output(h,13)#reclamar salida handle gpiopin level lfflags
lgpio.tx_pwm(h,13,500,p)#handle gpio pwmfrequency pwmdutycycle pulseoffset pulsecycles
#declarar el estado inicial del pwm

while 1:
    a = 0
    for a in range(20):
        print(f"Iteracion {a} PWM lgpio {p}")
        lgpio.tx_pwm(h,13,500,p)
        sleep(delay)
        p += 5
    
    #decrementa
    a = 0
    for a in range(20):
        print(f"Iteracion {a} PWM lgpio {p}")
        lgpio.tx_pwm(h,13,500,p)
        sleep(delay)
        p -= 5