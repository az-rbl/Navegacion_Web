import time
import gymnasium as gym
import miniwob
from miniwob.action import ActionTypes
# 1. Crear el entorno con renderizado visual para inspección
env = gym.make('miniwob/click-test-2-v1', render_mode='human')
obs, info = env.reset()
print("--- OBSERVACIÓN ---")
print("Llaves en el diccionario de observación:", obs.keys())
print("Instrucción (utterance):", obs.get('utterance'))
print("Dimensiones de la captura (screenshot shape):", obs['screenshot'].shape ,obs['screenshot'].dtype)
print(obs['dom_elements'])
print("\n--- ESPACIO DE ACCIONES ---")
print("Tipo de Action Space:", env.action_space)

env.close()