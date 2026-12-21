# BetGuardian · Integração do reconhecimento facial

### 🎯 Objetivo da Sprint
Evoluir o projeto de reconhecimento facial feito na Sprint 3, integrando ele de forma prática com o sistema principal do **case BetGuardian**, que aborda o tema de **apostas compulsivas**.

O reconhecimento facial agora é capaz de identificar o usuário em tempo real e registrar automaticamente eventos locais de reconhecimento em um arquivo (`event_log.json`), simulando uma integração prática com a aplicação principal.

---

## 👥 Integrantes do Grupo
- **550161** – Eduardo Osorio Filho  
- **550610** – Fabio Hideki Kamikihara  
- **550260** – Pedro Moura Barros  
- **98896** – Rodrigo Fernandes dos Santos  

---

## 📹 Vídeo de Demonstração

▶️ [Assista à apresentação no YouTube](https://youtu.be/tZbjNym2pSI)

---

## ⚙️ Tecnologias Utilizadas
- **Python 3.11+**
- **OpenCV (opencv-contrib-python)** → usado para captura, detecção e reconhecimento facial  
- **NumPy** → manipulação de dados e matrizes  
- **Requests** → simulação de integração com sistema externo  
- **JSON** → registro de eventos em arquivo local  

---

## 🗂️ Estrutura do Projeto

```
SPRINT4-IOT-IOB/
│
├── facial_recognition/
│   ├── detecta_face.py                # Script principal (coleta, treino e reconhecimento)
│   ├── haarcascade_frontalface_default.xml  # Modelo pré-treinado para detecção de rostos
│   ├── dataset/                       # Imagens capturadas do rosto
│   ├── model/                         # Modelo treinado (model.yml)
│   └── requirements.txt               # Dependências do projeto
│
├── integration/
│   ├── send_to_api.py                 # Simulação de integração com sistema
│   ├── config.json                    # Configurações básicas
│   └── event_log.json                 # Log automático dos reconhecimentos
│
└── README.md                          # Este arquivo
```

---

## 🚀 Como Executar o Projeto

### 1️⃣ Criar e ativar o ambiente virtual

No terminal, dentro da pasta do projeto:

```bash
python -m venv venv
venv\Scripts\activate
```

---

### 2️⃣ Instalar as dependências

Instale o gerenciador atualizado e as bibliotecas necessárias:

```bash
pip install --upgrade pip
pip install opencv-contrib-python==4.12.0.88
pip install numpy requests
```

O pacote `opencv-contrib-python` é essencial porque ele traz o módulo `cv2.face`, usado no reconhecimento facial.  
A versão simples do OpenCV (`opencv-python`) **não possui esse módulo**, por isso é importante instalar a versão `contrib`.

---

### 3️⃣ Verificar se o OpenCV está configurado corretamente

Execute o comando abaixo:

```bash
python -c "import cv2; print('cv2 version:', cv2.__version__); print('has face:', hasattr(cv2, 'face'))"
```

O retorno deve ser algo assim:
```
cv2 version: 4.12.0
has face: True
```

Se aparecer `has face: True`, significa que o módulo facial está disponível e tudo está pronto.

---

### 4️⃣ Coletar as imagens do rosto

Rode o comando abaixo para abrir a webcam e capturar suas imagens:

```bash
python -m facial_recognition.detecta_face --mode collect --name Pedro
```

O sistema vai abrir a câmera, capturar cerca de 20 imagens e salvar automaticamente em `facial_recognition/dataset/Pedro`.

Pressione **S** para salvar as imagens e **Q** para sair.

---

### 5️⃣ Treinar o modelo de reconhecimento facial

Com as imagens coletadas, execute o treino:

```bash
python -m facial_recognition.detecta_face --mode train
```

O modelo treinado será salvo em `facial_recognition/model/model.yml`.

---

### 6️⃣ Executar o reconhecimento facial e integração

Agora é só rodar o reconhecimento em tempo real:

```bash
python -m facial_recognition.detecta_face --mode recognize
```

O sistema vai abrir a webcam e começar a identificar o rosto em tempo real.  
Cada vez que o rosto for reconhecido, o evento é automaticamente registrado dentro de:

```
integration/event_log.json
```

O log contém informações como:

```json
{
    "usuario": "Pedro",
    "confianca": 52.7,
    "acao": "Reconhecimento Facial",
    "data_hora": "2025-10-13 21:04:05"
}
```

---

## 🔄 Integração Simulada

O arquivo `send_to_api.py` é responsável por simular a integração.  
Em vez de enviar os dados para uma API real, ele grava os eventos localmente no arquivo `event_log.json`.  
Isso demonstra a comunicação entre o módulo de IoT (reconhecimento facial) e o sistema principal.

---

## 🧩 Como o Sistema Funciona

1. O usuário executa o modo de **coleta** e tira fotos pela webcam.  
2. O sistema usa o OpenCV para **treinar** um modelo de reconhecimento facial.  
3. Quando executa o modo **reconhecer**, o programa abre a câmera, detecta o rosto e registra o evento em tempo real.  
4. Cada detecção é salva como um log local com nome, confiança e horário.

---

## 🧠 Aplicação no Case "Apostas Compulsivas"

No contexto do nosso case, esse módulo pode ser usado de várias formas:
- **Login ou autenticação facial** de usuários dentro do sistema BetGuardian.  
- **Controle de presença ou registro de acessos** a áreas restritas do app.  
- **Análise comportamental** (tempo de uso, frequência de acesso etc.).  

Mesmo de forma local, ele representa uma integração prática entre IoT e o sistema principal.

---

## 🧾 Conclusão

O projeto cumpre todos os requisitos da Sprint 4:
✅ Reconhecimento facial funcional  
✅ Integração prática simulada  
✅ Documentação completa  
✅ Código limpo e comentado  
✅ Demonstração em vídeo (funcionando em tempo real)

---



💡 *Projeto desenvolvido para a disciplina de IoT & IoB – FIAP – Sprint 4 (2025).*
