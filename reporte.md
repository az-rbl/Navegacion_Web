**1. ¿Qué forma (shape) y tipo de datos (dtype) tiene la observación visual (screenshot)?**

Matriz de enteros sin signo  (210, 160, 3) uint8

**2. ¿Qué información aporta el campo dom_elements dentro del diccionario de observación frente a procesar únicamente la imagen RGB?**

El campo dom_elements trae los elementos como son pasados al dom para ser procesados por el navegador, así que trae información importante y más reducida para navegar en la pagina web.

**3. ¿Cuál fue la tasa de éxito o recompensa media obtenida por el agente aleatorio?**

Recompensa promedio: -0.5318
Pasos promedio por episodio: 90.60

**4. En el Capítulo 14, el autor simplifica el espacio del ratón discretizándolo en una cuadrícula fija (grid de $10\times 10$ píxeles). ¿Por qué esta discretización facilita el entrenamiento en comparación con el espacio continuo original de coordenadas de pantalla?**

La discretización permite reducir el espacio de acción al pasarlo de una cantida inmensa de posibles lugares a solo una cuadrícula clicks en un numero manejable de puntos fijos

**5. ¿Qué componentes se guardan en el archivo de demostración (JSON) por cada paso ejecutado?**
Se guarda el nombre de la tarea, y una lista de estados, cada estado incluye el tiempo desde que ocurrio elepisodio,la acción específica tomada y la información del DOM.


**6. ¿Cómo se incorpora la pérdida por imitación (aprendizaje supervisado) a la función de pérdida del método de Policy Gradients/Actor-Critic?**
Las demostraciones humanas le permiten al agenteaprender sin tener que descubrir accione útiles al azar, se utiliza una perdiada de entropia cruzada entre los resultados y las acciones desadas, empujando a la red hacia las acciones tomadas en las demostraciones.