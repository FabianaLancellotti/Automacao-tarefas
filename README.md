## 🤖 Automação de Cadastro de Produtos – Python (RPA)
Script de automação robótica de processos (RPA) desenvolvido em Python para realizar o cadastro em massa de produtos em um sistema web, utilizando a biblioteca PyAutoGUI para simulação de interações humanas.

## 🚀 Funcionalidades
- Autenticação Automática: Inicialização do navegador e login no sistema de gestão.
- Leitura de Dados: Processamento de base de dados externa em formato .csv via biblioteca Pandas.
- Preenchimento Inteligente: Input automático de Código, Marca, Tipo, Categoria, Preço e Custo.
- Tratamento de Exceções: Lógica condicional para o preenchimento de campos opcionais (Observações).
- Interface Homem-Máquina: Script auxiliar para mapeamento de coordenadas de tela (pegar_posicao.py).

## 🛠 Tecnologias
- Python 3
- PyAutoGUI: Controle de mouse e teclado.
- Pandas: Manipulação e análise de dados.
- Time: Gestão de pausas e sincronização com o carregamento do sistema.

## 📈 Dados Processados (Exemplos)
A automação processa uma lista de diversos produtos, incluindo:
- Notebooks: Dell, Lenovo, Acer, Apple, HP, Samsung.
- Televisões: LG, Samsung, AOC, Toshiba, Philco.
- Celulares: Apple, Samsung, Xiaomi, Motorola.
- Outros: Câmeras, Relógios, Acessórios e Periféricos.

## ▶️ Como executar
- Instale as dependências necessárias:
Bash
python -m pip install pyautogui pandas openpyxl
- Certifique-se de que o arquivo produtos.csv está no mesmo diretório.
- (Opcional) Execute pegar_posicao.py para validar as coordenadas x e y dos campos no seu monitor.
- Execute o script principal: python codigo.py.

Atenção: Não utilize o mouse ou teclado enquanto o script estiver em execução.

## 📁 Estrutura do Projeto
- codigo.py: Script principal de automação.
- pegar_posicao.py: Utilitário para capturar as coordenadas do mouse.
- produtos.csv: Base de dados contendo o inventário a ser cadastrado.

## 📷 Preview

![Login](/screenshots/login.png) 
![Cadastro_Produtos](/screenshots/cadastro_produtos.png)

## 👩‍💻 Autora
Fabiana Lancellotti  
Transição de carreira para Data Analytics / BI
