#Ex 6
x, y, xant, yant = 0, 0, 0, 0;

x = int(input('Digite o valor de x: '));
y = int(input('Digite o valor de y: '));
xant = x;
yant = y;
y = xant;
x = yant;
print('Valores trocados: x = ', x, ' y = ', y);
