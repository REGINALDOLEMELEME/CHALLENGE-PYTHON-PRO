from pathlib import Path

from PIL import Image, ImageFilter, ImageOps


class ImageProcessor:
    """Handles all image transformation logic for the web app."""

    def __init__(self, output_dir: Path) -> None:
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def process(self, source_path: Path, operation: str) -> Path:
        """Apply a selected operation and return the output image path."""
        with Image.open(source_path) as img:
            if operation == "grayscale":
                result = ImageOps.grayscale(img)
            elif operation == "blur":
                result = img.filter(ImageFilter.GaussianBlur(radius=6))
            elif operation == "rotate":
                result = img.rotate(90, expand=True)
            elif operation == "mirror":
                result = ImageOps.mirror(img)
            elif operation == "contour":
                result = img.filter(ImageFilter.CONTOUR)
            elif operation == "invert":
                rgb_image = img.convert("RGB")
                result = ImageOps.invert(rgb_image)
            else:
                raise ValueError("Invalid operation selected")

            output_path = self.output_dir / f"processed_{operation}_{source_path.name}"
            result.save(output_path)
            return output_path
