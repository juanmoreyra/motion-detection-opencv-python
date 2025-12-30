import cv2
import time
from datetime import datetime #importo la clase datetime de la libreria datetime
import pandas

#----------------------------------------INICIALIZACIÓN--------------------------------------------
first_frame = None
status_list = [None,None]
times = []
#df = pandas.DataFrame(columns=["Start","End"]) #tabla con dos columnas, Start & End
df = pandas.DataFrame({"Start": pandas.Series(dtype='datetime64[ns]'), "End": pandas.Series(dtype='datetime64[ns]')})

video = cv2.VideoCapture(0)
#0 cámara integrada, 1 externa; tmb se puede poner el nombre del video, etc.

while True:
    check, frame = video.read()
    status = 0 #motion or no motion (0)
#----------------------------------------BLURREO--------------------------------------------
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    #blurrear para reducir el ruido de la imagen y calcular mejor la diferencia
    gray = cv2.GaussianBlur(gray, (21,21), 0)

#----------------------------------------PRIMER FRAME--------------------------------------------
    if first_frame is None:
        first_frame = gray
        continue        #vuelve al principio del loop en lugar de realizar lo de abajo.

#----------------------------------------DIFERENCIA DE FRAMES--------------------------------------------
    #diferencia de primer frame y frame actual
    delta_frame = cv2.absdiff(first_frame,gray)
    #umbral
    thresh_frame = cv2.threshold(delta_frame, 30, 255, cv2.THRESH_BINARY)[1]
    #suavizo umbral
    thresh_frame = cv2.dilate(thresh_frame, None, iterations=2)
    #encontrar contornos en umbral
    (cnts,_) = cv2.findContours(thresh_frame.copy(), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

#----------------------------------------FILTRO DE RUIDO--------------------------------------------
    #filtrar las areas pequeñas. cnts guarda las áreas blancas del frame.
    for contour in cnts:
        if cv2.contourArea(contour) < 10000:
            continue #chequea el siguiente countour, ignorá el que cumpla la condición
        
        status = 1 #motion detected cuando el área es grande
        #dibujo rectángulo
        (x, y, w, h) = cv2.boundingRect(contour)
        cv2.rectangle(frame, (x, y), (x+w,y+h), (0,255,0), 3)
    
#----------------------------------------CAPTURAR EVENTOS--------------------------------------------    
    status_list.append(status)
    if status_list[-1]==1 and status_list[-2]==0:
        times.append(datetime.now())
    if status_list[-1]==0 and status_list[-2]==1:
        times.append(datetime.now())

#----------------------------------------VENTANAS DE VIDEO--------------------------------------------
    cv2.imshow("Gray Frame",gray)
    cv2.imshow("Delta Frame",delta_frame)
    cv2.imshow("Thresh Frame",thresh_frame)
    cv2.imshow("Color Frame",frame)

#----------------------------------------CERRAR VENTANAS--------------------------------------------    
    key = cv2.waitKey(1) #mantiene un milisegundo
    if key==ord("q"): #al apretar q, se para
        if status == 1:
            times.append(datetime.now())
        break
    
#----------------------------------------DESTRUIR VENTANAS--------------------------------------------
#Status list es para ver en qué momentos se detectó motion y en cuáles no
print(status_list)
print(times)
#----------------------------------------AGREGO FILAS--------------------------------------------
for i in range(0,len(times),2):
    #df = pandas.concat({"Start":times[i], "End":times[i+1]},ignore_index=True)
    df = pandas.concat(
    [df, pandas.DataFrame([{"Start": times[i], "End": times[i+1]}])],
    ignore_index=True)
#----------------------------------------ARCHIVO CSV--------------------------------------------
df.to_csv("Times.csv")
#soltar la cámara
video.release()
cv2.destroyAllWindows()