from PIL import Image
import os

def create_dummy_image(width, height, color, filename, output_dir):
    img = Image.new('RGB', (width, height), color = color)
    output_path = os.path.join(output_dir, filename)
    img.save(output_path)
    print(f"Created dummy image: {output_path}")

if __name__ == "__main__":
    current_dir = os.path.dirname(os.path.abspath(__file__))
    create_dummy_image(3240, 1440, 'red', 'test_image.jpg', current_dir)
