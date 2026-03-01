import uuid
from pathlib import Path

from flask import Flask, redirect, render_template, request, send_file, session, url_for
from werkzeug.utils import secure_filename

from image_processor import ImageProcessor


class ImageChallengeApp:
    """Web app wrapper using Flask for image transformations."""

    ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "bmp", "webp"}
    SUPPORTED_LANGUAGES = {"pt", "en"}
    TRANSLATIONS = {
        "pt": {
            "title": "Python Pro - Editor de Imagens",
            "heading": "Python Pro - Aplicativo de Filtros de Imagem",
            "subtitle": "Envie uma imagem, escolha uma transformacao e faca o download do resultado.",
            "choose_operation": "Selecione uma operacao",
            "process_button": "Processar imagem",
            "download": "Baixar imagem processada",
            "original": "Original",
            "processed": "Processada",
            "success": "Imagem processada com sucesso",
            "error_choose_image": "Selecione um arquivo de imagem.",
            "error_invalid_format": "Formato de arquivo nao suportado.",
            "error_invalid_operation": "Operacao selecionada e invalida.",
        },
        "en": {
            "title": "Python Pro - Image Editor",
            "heading": "Python Pro - Image Filter App",
            "subtitle": "Upload an image, choose a transformation, and download the result.",
            "choose_operation": "Select an operation",
            "process_button": "Process image",
            "download": "Download processed image",
            "original": "Original",
            "processed": "Processed",
            "success": "Image processed successfully",
            "error_choose_image": "Please choose an image file.",
            "error_invalid_format": "Unsupported file format.",
            "error_invalid_operation": "Selected operation is invalid.",
        },
    }
    OPERATION_LABELS = {
        "pt": {
            "grayscale": "Escala de cinza",
            "blur": "Desfoque (forte)",
            "rotate": "Rotacionar 90°",
            "mirror": "Espelhar",
            "contour": "Contorno",
            "invert": "Inverter cores",
        },
        "en": {
            "grayscale": "Grayscale",
            "blur": "Blur (strong)",
            "rotate": "Rotate 90°",
            "mirror": "Mirror",
            "contour": "Contour",
            "invert": "Invert colors",
        },
    }

    def __init__(self) -> None:
        self.base_dir = Path(__file__).resolve().parent
        self.upload_dir = self.base_dir / "static" / "uploads"
        self.output_dir = self.base_dir / "static" / "outputs"
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)

        self.processor = ImageProcessor(self.output_dir)
        self.app = Flask(__name__)
        self.app.secret_key = "python_pro_challenge_secret_key"
        self._register_routes()

    def _allowed_file(self, filename: str) -> bool:
        return "." in filename and filename.rsplit(".", 1)[1].lower() in self.ALLOWED_EXTENSIONS

    def _current_language(self) -> str:
        lang = session.get("lang", "pt")
        if lang not in self.SUPPORTED_LANGUAGES:
            return "pt"
        return lang

    def _register_routes(self) -> None:
        @self.app.route("/set-language/<lang>")
        def set_language(lang: str):
            if lang in self.SUPPORTED_LANGUAGES:
                session["lang"] = lang
            return redirect(url_for("index"))

        @self.app.route("/", methods=["GET", "POST"])
        def index():
            lang = self._current_language()
            t = self.TRANSLATIONS[lang]
            operation_labels = self.OPERATION_LABELS[lang]

            processed_file = None
            uploaded_file = None
            selected_operation = None
            selected_operation_label = None
            error_message = None

            if request.method == "POST":
                operation = request.form.get("operation", "")
                selected_operation = operation
                selected_operation_label = operation_labels.get(operation)
                image_file = request.files.get("image")

                if not image_file or image_file.filename == "":
                    error_message = t["error_choose_image"]
                elif not self._allowed_file(image_file.filename):
                    error_message = t["error_invalid_format"]
                else:
                    safe_name = secure_filename(image_file.filename)
                    unique_name = f"{uuid.uuid4().hex}_{safe_name}"
                    uploaded_path = self.upload_dir / unique_name
                    image_file.save(uploaded_path)
                    uploaded_file = uploaded_path.name

                    try:
                        output_path = self.processor.process(uploaded_path, operation)
                        processed_file = output_path.name
                    except ValueError:
                        error_message = t["error_invalid_operation"]

            return render_template(
                "index.html",
                lang=lang,
                t=t,
                operation_labels=operation_labels,
                processed_file=processed_file,
                uploaded_file=uploaded_file,
                selected_operation=selected_operation,
                selected_operation_label=selected_operation_label,
                error_message=error_message,
            )

        @self.app.route("/download/<filename>")
        def download(filename: str):
            file_path = self.output_dir / filename
            return send_file(file_path, as_attachment=True)

    def run(self) -> None:
        self.app.run(debug=True)


if __name__ == "__main__":
    ImageChallengeApp().run()
