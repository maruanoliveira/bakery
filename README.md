# Aplicação (Bakery in Time)
- Aluno: Maruan Oliveira
- Curso: EADG2286-EADADS8A-202611
- URL projeto Github: https://github.com/maruanoliveira/bakery

## Objetivo 
Auxiliar a direção da padaria a prever horarios de pico e tipos de pães mais buscados antecipadamente e auxiliar os clientes com previsão de demanda das filas presencialmente, permitindo aos clientes buscar melhores horários ou se anteciparem.

- Objetivo secundario: Site desenvolvido mobile first, ou seja, o foco da experiência é que o cliente acesse pelo celular, pois clientes que querem comprar pães estão muitras vezes em deslocamento ou acabaram de acordar e não vão ligar um computador ou notebook.

Fora do escopo: Não será trabalhado controle ou venda de pães de venda online, apenas auxiliar a administração e clientes na previsão de demanda.

## Fluxo do site
- Admin cadastra os tipos de pães, horários de saída e volume previsto de cada fornada disponíveis na padaria
- Cliente informa quando pretende buscar o pão e a padaria se prepara para os horários de pico.
- Após preenchimento do formulário, cliente é informado da demanda atual para aquele dia específico
- Equipe da padaria pode consultar pelo site /dashboard, preenchendo o dia de interesse e será informado qual a demanda atual daquele dia para os horários disponíveis.


## Fluxo Visual

### Telas do Admin
- Visão do order como novo model disponível no painel admin

![00-admin-model-order](bakery/docs/00-admin-model-order.png)

- Formulario de cadastro preenchido de disponibilidade  de tipos de pães

![00-admin-formulario-order](bakery/docs/00-admin-formulario-order.png)

### Telas da Home Web

- Tela Home com formulário de disponibilidade a ser preenchido pelo cliente com todos os campos vazios (estado inicial ao carregar o site)

![01-web-home-sem-preenchimento](bakery/docs/01-web-home-sem-preenchimento.png)

- Tela Home com formulário de disponibilidade com todos os campos preenchidos

![02-web-home-form-preenchido](bakery/docs/02-web-home-form-preenchido.png)

- Tela Home com formulário de disponibilidade enviado. Ao lado é apresentado mensagem de "obrigado" com resultado da disponibilidade do tipo de pão para a data especificada.

![03-web-home-form-enviado](bakery/docs/03-web-home-form-enviado.png)

### Telas da Home Mobile

- Tela Home com formulário de disponibilidade a ser preenchido pelo cliente com todos os campos vazios (estado inicial ao carregar o site)

![01-mobile-home-sem-preenchimento](bakery/docs/01-mobile-home-sem-preenchimento.png)

- Tela Home com formulário de disponibilidade com todos os campos preenchidos

![02-mobile-form-preenchido](bakery/docs/02-mobile-form-preenchido.png)

- Tela Home com formulário de disponibilidade enviado. Ao lado é apresentado mensagem de "obrigado" com resultado da disponibilidade do tipo de pão para a data especificada (primeira aba de rolagem)

![03-mobile-home-form-enviado-1](bakery/docs/03-mobile-home-form-enviado-1.png)

- Tela Home com formulário de disponibilidade enviado. Ao lado é apresentado mensagem de "obrigado" com resultado da disponibilidade do tipo de pão para a data especificada (segunda aba de rolagem)

![03-mobile-home-form-enviado-2](bakery/docs/03-mobile-home-form-enviado-2.png)


### Tela do Dashboard Mobile

- Tela que a equipe acessa para verificar a demanda do dia naquele momento. 

![04-mobile-dashboard](bakery/docs/04-mobile-dashboard.png)

### Tela do Dashboard Web

- Tela que a equipe acessa para verificar a demanda do dia naquele momento. 

![04-web-dashboard](bakery/docs/04-web-dashboard.png)

## Tecnologias
- Python 3.12
- Django 6.1 (models, forms, views, templates e admin)
- SQLite
- HTML e CSS
- Bootstrap 5.3 (via CDN)
- Google Fonts (Prata, Lato e Great Vibes)
- Git e GitHub

## Setup (Windows + Git Bash)

```bash
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
- Site: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Painel da equipe: http://127.0.0.1:8000/dashboard/

## Configuração do Admin
No admin, cadastre os tipos de pão e as faixas de horário antes de usar o formulário na visão do cliente.