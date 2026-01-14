#mecquatrobarras
#Programa que ajusta ângulos de um mecanismo cinemático e exibe o desenho da condição
import math
import turtle
def main():
    r2, r3, r4, r1, angulo_2, itera = interface()
    angulo_3 = 30
    angulo_4 = 90
    teta_2 = math.radians(angulo_2)
    teta_3 = math.radians(angulo_3)
    teta_4 = math.radians(angulo_4)

    i = 0
    #Iniciando o loop de um método de Newton Rapson para determinar o valor dos ângulos
    while itera:
        errox = funcao_errox(teta_3, teta_4, r1, r2, r3, r4, teta_2)
        erroy = funcao_erroy(teta_3, teta_4, r1, r2, r3, r4, teta_2)
        if errox > 0.001 or errox < -0.001:
            teta_3, teta_4 = serie_taylorf1(teta_3, teta_4, errox, erroy, r3, r4)
            i = i + 1
        elif erroy > 0.001 or erroy < -0.001:
            teta_3, teta_4 = serie_taylorf2(teta_3, teta_4, errox, erroy, r3, r4)
            i = i + 1
        else:
            itera = False
            angulo_3 = math.degrees(teta_3)
            angulo_4 = math.degrees(teta_4)
            animacao(angulo_2, r2, angulo_3, r3, angulo_4, r4, i)
def interface():
    tela = turtle.Screen()
    tela.setup(width=600, height=600)
    tela.title("mecaquatrobarras")
    cursor = turtle.Turtle()
    cursor.hideturtle()
    cursor.penup()
    cursor.setpos(-250, 250)
    cursor.pendown()
    cursor.write("Bem vindo! Vamos calcular os ângulos de um mecanismo quatro barras manivela-seguidor")
    cursor.penup()
    cursor.setpos(-250, 225)
    cursor.pendown()
    cursor.write("Informe o tamanho dos elos e o ângulo da manivela nas caixas de texto ")
    #Recebendo os valores
    elo2 = float(tela.numinput("manivela:", "em mm"))
    elo3 = float(tela.numinput("elo adjacente:", "em mm"))
    elo4 = float(tela.numinput("seguidor:", "em mm"))
    elo1 = float(tela.numinput("barra fixa:", "em mm"))
    angulo_2 = float(tela.numinput("ângulo da manivela:", "em graus"))
    itera = condicao(elo2, elo3, elo4, elo1)
    if itera == True:
        cursor.penup()
        cursor.setpos(-250, 200)
        cursor.pendown()
        cursor.write("A condição de Grashof foi atendida")
    else:
        cursor.penup()
        cursor.setpos(-250, 200)
        cursor.pendown()
        cursor.write("A condição de Grashof não foi atendida, reinicie o programa")
        itera = False
    return elo2, elo3, elo4, elo1, angulo_2, itera
    turtle.done()
    
def condicao(r2, r3, r4, r1):
    lista = [r1, r2, r3, r4]
    #Checado as condições
    if r2 != min(lista, key=int):
        itera = False
    else:
        s = r2
        lista.remove(s)
        l = max(lista, key=int)
        lista.remove(l)
        if (s+l) <= (lista[0]+lista[1]):
            itera = True
        else:
            itera = False
    return itera


    
def serie_taylorf1(x, y, errox, erroy, r3, r4):
    delta_3_sobre_delta_4 = (erroy + math.cos(y)*r4)/(math.cos(x)*r3)
    delta_4 =(errox)/((math.sin(y)*r4)-((math.sin(x)*r3)*delta_3_sobre_delta_4))
    delta_3 = delta_3_sobre_delta_4*delta_4
    teta_3 = x + delta_3
    teta_4 = y + delta_4
    return teta_3, teta_4

def serie_taylorf2(x, y, errox, erroy, r3, r4):
    delta_4_sobre_delta_3 = (errox + math.sin(x)*r3)/(math.sin(y)*r4)
    delta_3 =(erroy)/((math.cos(x)*r3)-((math.cos(y)*r4)*delta_4_sobre_delta_3))
    delta_4 = delta_4_sobre_delta_3*delta_3
    teta_3 = x + delta_3
    teta_4 = y + delta_4
    return teta_3, teta_4
def funcao_errox(x, y, r1, r2, r3, r4, teta_2):
    errox = r1 + (r4*(math.cos(y))) - (r2*(math.cos(teta_2))) - (r3*(math.cos(x)))
    return errox
def funcao_erroy(x, y, r1, r2, r3, r4, teta_2):
    erroy = r4*(math.sin(y)) - r2*(math.sin(teta_2)) - r3*(math.sin(x))
    return erroy

def animacao(angulo_2, r2, angulo_3, r3, angulo_4, r4, i):
   tela = turtle.Screen()
   tela.setup(width=600, height=600)
   tela.bgcolor("black")
   tela.title("Desenho do mecanismo")
   #Será necessário fazer uma razão de proporcionalidade para ajustar o mecanismo à tela.
   #A posição será exibida fora de escala
   razao_r3_r2 = r3/r2
   razao_r4_r2 = r4/r2
   r2 = 100
   r3 = 100*razao_r3_r2
   r4 = 100*razao_r4_r2
   barra = turtle.Turtle()
   barra.color("white")
   barra.fillcolor("white")
   barra.penup()
   barra.setpos(-150, 0)
   barra.pendown()
   barra.dot("white")
   barra.left(angulo_2)
   barra.color("blue")
   barra.fillcolor("blue")
   barra.forward(r2)
   barra.right(angulo_2)
   barra.left(angulo_3)
   barra.color("red")
   barra.fillcolor("red")
   barra.forward(r3)
   barra.right(angulo_3)
   angulo_corrigido = 180 - angulo_4
   barra.right(angulo_corrigido)
   barra.color("yellow")
   barra.fillcolor("yellow")
   barra.forward(r4)
   barra.dot("white")
   barra.color("white")
   barra.fillcolor("white")
   barra.penup()
   barra.setpos(-270,-200)
   barra.hideturtle()
   barra.write(f'Para o angulo da barra 2 de {angulo_2}, o angulo da barra 3 é {angulo_3 :.2f} graus e o angulo da barra 4 é {angulo_4 :.2f} graus')
   barra.screen.mainloop()


if __name__ == "__main__":
    main()