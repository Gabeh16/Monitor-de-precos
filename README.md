# Monitor de Preços com Selenium

Projeto desenvolvido em Python para monitorar preços de produtos automaticamente utilizando Selenium e armazenar o histórico em arquivo CSV.

---

## Funcionalidades

* Busca automática de produtos
* Coleta de preços em tempo real
* Armazenamento em CSV
* Registro de data e hora
* Histórico de preços
* Atualização contínua dos dados

---

## Tecnologias utilizadas

* Python
* Selenium
* Pandas

---

## Estrutura do projeto

```id="u0xwy9"
price-monitor/
│
├── main.py
├── historico.csv
├── requirements.txt
└── README.md
```

---

## Como executar

1. Clone o repositório:

```id="qf1ro7"
git clone https://github.com/SEU_USUARIO/price-monitor.git
```

2. Acesse a pasta:

```id="ezilu3"
cd price-monitor
```

3. Crie e ative o ambiente virtual:

```id="i23465"
python -m venv .venv
.venv\Scripts\activate
```

4. Instale as dependências:

```id="g87gly"
pip install -r requirements.txt
```

5. Execute o projeto:

```id="lao9ck"
python main.py
```

---

## Exemplo de saída (CSV)

| produto       | preco | data       |
| ------------- | ----- | ---------- |
| Notebook Dell | 3000  | 2026-05-04 |
| Notebook Acer | 2500  | 2026-05-04 |

---

## Possíveis melhorias

* Alerta de queda de preço
* Envio de notificações (email/WhatsApp)
* Monitoramento de produtos específicos
* Execução automática (agendador)
* Interface gráfica

---

## Observações

Este projeto tem fins educacionais. Sites podem alterar sua estrutura HTML ou restringir automações.

---

## Objetivo

Demonstrar conhecimentos em:

* Automação com Selenium
* Manipulação de dados com Pandas
* Estruturação de projetos em Python

---

## Autor

Desenvolvido por Gabriel
