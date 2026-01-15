🎯 Objetivo do Projeto

Este projeto tem como objetivo automatizar o processo de cadastro de produtos em um sistema web, eliminando tarefas manuais repetitivas.
A automação simula interações humanas com o computador, realizando login no sistema, leitura de dados de um arquivo CSV e preenchimento automático de formulários.


🛠️ Tecnologias Utilizadas
Python → linguagem principal do projeto
PyAutoGUI → automação de mouse, teclado e interface gráfica
Pandas → leitura e manipulação de dados do arquivo CSV
CSV → fonte de dados estruturados dos produtos

📁 projeto-automacao
│
├── bot_script.py        # Script principal da automação
├── auxiliar.py          # Script auxiliar para capturar coordenadas da tela
├── produtos.csv         # Base de dados com informações dos produtos

1️⃣ Captura de Coordenadas da Tela

O arquivo auxiliar.py é utilizado para identificar a posição exata do mouse na tela:
time.sleep(5)
print(pyautogui.position())
➡️ Isso permite mapear com precisão os campos do formulário que serão clicados durante a automação.


2️⃣ Inicialização do Ambiente
No bot_script.py, o PyAutoGUI é configurado com um pequeno atraso entre ações para maior estabilidade:
pyautogui.PAUSE = 1
Isso evita falhas causadas por execuções rápidas demais.

3️⃣ Abertura do Navegador e Acesso ao Sistema

A automação:

Abre o menu iniciar
Executa o navegador Edge
Acessa a URL do sistema

pyautogui.press("win")
pyautogui.write("Edge")
pyautogui.press("enter")

4️⃣ Login Automatizado

Utilizando coordenadas fixas, o script:
Clica nos campos de e-mail e senha
Preenche as credenciais
Confirma o login

pyautogui.click(x=751, y=459)
pyautogui.write("email")


5️⃣ Leitura da Base de Dados
O arquivo produtos.csv é lido com Pandas:
tabela = pd.read_csv("produtos.csv")
Cada linha representa um produto a ser cadastrado no sistema.


6️⃣ Cadastro Automático dos Produtos
A automação percorre todas as linhas do CSV:

for linha in tabela.index:

Para cada produto:
Clica no formulário
Preenche os campos (código, marca, tipo, categoria, preço, custo e observação)
Confirma o cadastro
Rola a tela para preparar o próximo registro
O preenchimento é feito simulando digitação humana com o teclado.

7️⃣ Tratamento de Dados Opcionais

O campo de observação (obs) só é preenchido caso não esteja vazio:

if obs != "nan":
    pyautogui.write(obs)

Isso evita erros no envio do formulário.

Este projeto demonstra, na prática, como a automação de tarefas com Python pode ser aplicada para resolver problemas reais de produtividade, integrando controle de interface gráfica e manipulação de dados estruturados.

É um projeto ideal para demonstrar conhecimentos em:

Automação de processos

Python aplicado

Lógica de programação

Integração entre dados e sistemas


