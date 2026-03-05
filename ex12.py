#Ex 12
nasc, idade, atual, futuro = 0, 0, 0, 0;

nasc = int(input('Digite o ano do seu nascimento: '));
atual = int(input('Digite o ano atual: '));
idade = atual - nasc;
futuro = idade + 17;
print('Você tem ', idade, ' anos, e tera ', futuro, ' após 17 anos');

