# Python Pro - Projeto Pratico (Flask + Pillow)

Projeto web de processamento de imagens para a tarefa do curso Python Pro.

Atende aos requisitos:
- Usa biblioteca permitida: `Flask`
- Usa classes (`ImageChallengeApp` e `ImageProcessor`)
- Inclui `requirements.txt`
- Inclui `README.md` com descricao e funcionalidades

## Visao geral
A aplicacao permite:
- Enviar imagem (`png`, `jpg`, `jpeg`, `bmp`, `webp`)
- Escolher uma transformacao
- Visualizar preview da imagem original e processada
- Baixar o arquivo processado
- Alternar idioma da interface com botoes `PT` e `EN`

## Funcionalidades de imagem
- `grayscale`: escala de cinza
- `blur`: desfoque forte
- `rotate`: rotacao 90 graus
- `mirror`: espelhamento horizontal
- `contour`: contorno
- `invert`: inversao de cores

## Troca de idioma
- O idioma e alternado no topo da pagina pelos botoes `PT` e `EN`.
- A troca atualiza textos da interface e mensagens de erro/sucesso.

## Estrutura do projeto
- `app.py`: classe `ImageChallengeApp` (rotas Flask, idioma, upload/download)
- `image_processor.py`: classe `ImageProcessor` (processamento de imagem)
- `templates/index.html`: interface da aplicacao
- `static/uploads/`: imagens enviadas
- `static/outputs/`: imagens processadas

## Como executar (Windows PowerShell)
1. Criar ambiente virtual (opcional):
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Instalar dependencias:
```powershell
pip install -r requirements.txt
```

3. Iniciar aplicacao:
```powershell
python app.py
```

4. Abrir no navegador:
- `http://127.0.0.1:5000`

## Dependencias
As dependencias estao em `requirements.txt`:
- `Flask`
- `Pillow`
