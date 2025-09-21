import turtle

# Crear dos tortugas
t1 = turtle.Turtle()
t2 = turtle.Turtle()

# Configurar color y velocidad (más lento)
t1.color("red")
t2.color("blue")
t1.speed(1)
t2.speed(1)

# Posicionar las tortugas en lugares separados
t1.penup()
t1.goto(-100, 0)
t1.pendown()

t2.penup()
t2.goto(100, 0)
t2.pendown()

# Dibujo simultáneo de cuadrados
for _ in range(4):
    t1.forward(50)
    t1.left(90)
    t2.forward(50)
    t2.right(90)

# Ocultar tortugas y finalizar
t1.hideturtle()
t2.hideturtle()

turtle.done()
