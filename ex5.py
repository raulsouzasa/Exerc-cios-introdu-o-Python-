#Ex 5
a, b, c, delta, xi, xii = 0, 0, 0, 0, 0, 0;

a = float(input('Digite o valor de A: '));
b = float(input('Digite o valor de B: '));
c = float(input('Digite o valor de C: '));
delta = (b**2) -4 * (a * c);
xi = (-b + delta ** 0.5) / 2 * a;
xii = (-b - delta ** 0.5) / 2 * a;
print('Raízes: x1 = ', xi, ' x2 = ', xii);

