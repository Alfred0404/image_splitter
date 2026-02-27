import argparse
from PIL import Image
import os
from colorama import init, Fore, Style

# Initialize colorama for colored terminal output
init(autoreset=True)

def split_image(input_image_path, n_out, output_dir=None):
    """
    Splits an image horizontally into n_out equal-width images.
    """
    try:
        img = Image.open(input_image_path)
    except FileNotFoundError:
        print(f"{Fore.RED}Error: Input image not found at {input_image_path}")
        return
    except Exception as e:
        print(f"{Fore.RED}Error opening image: {e}")
        return

    width, height = img.size
    
    # Validate image format
    supported_formats = ['jpeg', 'png', 'webp']
    input_format = img.format.lower()
    if input_format not in supported_formats:
        print(f"{Fore.RED}Error: Unsupported input image format '{img.format}'. Supported formats are JPG, PNG, WEBP.")
        return

    if width % n_out != 0:
        print(f"{Fore.RED}Error: Image width ({width}px) is not perfectly divisible by n_out ({n_out}).")
        return

    split_width = width // n_out

    if output_dir is None:
        output_dir = os.path.dirname(input_image_path)
        if not output_dir: # If input_image_path was just a filename in current dir
            output_dir = "."
    
    # Create output directory if it doesn't exist
    if not os.path.exists(output_dir):
        try:
            os.makedirs(output_dir)
            print(f"{Fore.GREEN}Created output directory: {output_dir}")
        except Exception as e:
            print(f"{Fore.RED}Error creating output directory: {e}")
            return

    base_name = os.path.splitext(os.path.basename(input_image_path))[0]
    output_format = input_format # Preserve original format

    for i in range(n_out):
        left = i * split_width
        upper = 0
        right = (i + 1) * split_width
        lower = height
        
        cropped_img = img.crop((left, upper, right, lower))
        
        output_filename = os.path.join(output_dir, f"{base_name}_{i+1}.{output_format}")
        
        try:
            cropped_img.save(output_filename, format=output_format)
            print(f"{Fore.CYAN}Saved {output_filename}")
        except Exception as e:
            print(f"{Fore.RED}Error saving image {output_filename}: {e}")

def main():
    parser = argparse.ArgumentParser(description="Split an image horizontally into N equal parts.")
    parser.add_argument("--input_image", required=True, help="Path to the input image file.")
    parser.add_argument("--num_output", type=int, required=True, help="Number of output images to split into.")
    parser.add_argument("--output_dir", help="Directory to save the output images. Defaults to the input image's directory.")

    args = parser.parse_args()

    if args.num_output <= 0:
        print(f"{Fore.RED}Error: --num_output must be a positive integer.")
        return

    split_image(args.input_image, args.num_output, args.output_dir)

if __name__ == "__main__":
    main()
