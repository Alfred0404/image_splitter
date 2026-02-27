# Image Splitter

A simple CLI tool to split an image horizontally into N equal-width parts.

## Installation

### 1. Direct Usage (no installation)
First, install the required dependencies:
```bash
pip install -r requirements.txt
```
Then run with `python`:
```bash
python src/image_splitter.py --input_image path/to/image.jpg --num_output 3
```

### 2. Install as a System Command
To use it as a real CLI tool (e.g., `image-splitter` instead of `python image_splitter.py`), run this command from the project root:
```bash
pip install .
```
Now you can use it from anywhere:
```bash
image-splitter --input_image path/to/image.jpg --num_output 3
```

## Usage

```bash
image-splitter --input_image path/to/image.jpg --num_output 3 --output_dir results
```

- `--input_image`: Path to the source image (JPG, PNG, WEBP).
- `--num_output`: Number of equal-width images to create.
- `--output_dir` (Optional): Directory to save the output. Defaults to the input image's directory.
