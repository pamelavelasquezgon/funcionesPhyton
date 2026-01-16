
def calculartiempo(filas, topelectura):
    tiempototal = 0
    tiempototal = filas/topelectura
    if filas%topelectura !=0:
        tiempototal = tiempototal + filas%topelectura/topelectura
    print("el tiempo que demora es: ", tiempototal)
    
calculartiempo(13,2)

def invertirordenclaves(clave):
    z=0
    x = clave
    while x>0:
        k = x%10
        z = z*10 + k
        x = x//10
    print(z)