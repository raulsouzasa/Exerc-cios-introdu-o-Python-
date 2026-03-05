#Ex 16
horas, valor, desconto, dependentes, salario, liquido = 0, 0, 0, 0, 0, 0;

horas = float(input('Digite a quantidade de horas trabalhadas: '));
valor = float(input('Digite o valor por hora: '));
desconto = float(input('Digite o percentual de desconto: '));
dependentes = float(input('Digite o numero de dependentes: '));
salario = horas * valor;
liquido = (salario - (salario * (desconto / 100))) + 100 * dependentes;
print('Salario a receber = ', liquido);
