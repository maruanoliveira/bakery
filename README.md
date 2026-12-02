# Aplicação (Bakery in Time)

## Objetivo 
Auxiliar a direção da padaria a prever horarios de pico e tipos de pães mais buscados antecipadamente e auxiliar os clientes com previsão de demanda das filas presencialmente, permitindo aos clientes buscar melhores horários ou se anteciparem.

- Objetivo secundario: Site desenvolvido mobile first, ou seja, o foco da experiência é que o cliente acesse pelo celular, pois clientes que querem comprar pães estão muitras vezes em deslocamento ou acabaram de acordar e não vão ligar um computador ou notebook.

Fora do escopo: Não será trabalhado controle ou venda de pães de venda online, apenas auxiliar a administração e clientes na previsão de demanda.

## Fluxo do site
- Admin cadastra os tipos de pães, horários de saída e volume previsto de cada fornada disponíveis na padaria
- Cliente informa quando pretende buscar o pão e a padaria se prepara para os horários de pico.
- Após preenchimento do formulário, cliente é informado da demanda atual para aquele dia específico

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

## Configuração do projeto
No admin, cadastre os tipos de pão e as faixas de horário antes de usar o formulário na visão do cliente.
