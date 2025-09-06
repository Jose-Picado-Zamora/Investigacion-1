import tensorflow as tf

# Crear variable que TensorFlow puede rastrear
x = tf.Variable(3.0)

# Grabar operaciones para calcular derivadas
with tf.GradientTape() as tape:
   y = x**2  # Función: f(x) = x²

# Calcular derivada automáticamente
dy_dx = tape.gradient(y, x)

print(f"Valor de x: {x.numpy()}")
print(f"Valor de y (x^2): {y.numpy()}")
print(f"Derivada de y con respecto a x: {dy_dx.numpy()}")