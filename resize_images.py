#!/usr/bin/env python3
"""
Script to resize images to 50% of original size with 80% quality in JPG format
"""

from PIL import Image
import os
from pathlib import Path

# Register support for HEIC/HEIF
try:
    from pillow_heif import register_heif_opener
    register_heif_opener()
except ImportError:
    pass

def resize_image(input_path, output_path, quality=80, scale=0.5):
    """
    Resizes an image to the specified percentage and saves as JPG.
    
    Args:
        input_path (str): Path to the input image
        output_path (str): Path where to save the resized image
        quality (int): JPG quality (0-100), default 80
        scale (float): Scale factor (0-1), default 0.5 (50%)
    """
    try:
        # Open image
        img = Image.open(input_path)
        
        # Calculate new dimensions
        new_width = int(img.width * scale)
        new_height = int(img.height * scale)
        
        # Resize using LANCZOS for better quality
        resized_img = img.resize((new_width, new_height), Image.Resampling.LANCZOS)
        
        # Convert to RGB if necessary (for PNGs with transparency)
        if resized_img.mode in ('RGBA', 'LA', 'P'):
            rgb_img = Image.new('RGB', resized_img.size, (255, 255, 255))
            rgb_img.paste(resized_img, mask=resized_img.split()[-1] if resized_img.mode in ('RGBA', 'LA') else None)
            resized_img = rgb_img
        
        # Save as JPG with specified quality
        resized_img.save(output_path, 'JPEG', quality=quality, optimize=True)
        
        original_size = os.path.getsize(input_path) / (1024 * 1024)  # MB
        resized_size = os.path.getsize(output_path) / (1024 * 1024)  # MB
        
        print(f"✓ {os.path.basename(input_path)}")
        print(f"  Dimensions: {img.width}x{img.height} → {new_width}x{new_height}")
        print(f"  Size: {original_size:.2f}MB → {resized_size:.2f}MB")
        print()
        
    except Exception as e:
        print(f"✗ Error processing {input_path}: {e}")

def main():
    """Process all images in the img-to-resize folder"""
    
    input_dir = Path('img-to-resize')
    output_dir = Path('resized-img')
    
    # Verify folders exist
    if not input_dir.exists():
        print(f"Error: Folder '{input_dir}' does not exist")
        return
    
    output_dir.mkdir(exist_ok=True)
    
    # Supported image extensions
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.gif', '.webp', '.heic', '.heif'}
    
    # Process images
    images = [f for f in input_dir.iterdir() if f.suffix.lower() in image_extensions]
    
    if not images:
        print(f"No images found in '{input_dir}'")
        return
    
    print(f"Resizing {len(images)} image(s)...\n")
    
    for image_path in images:
        output_path = output_dir / f"{image_path.stem}_resized.jpg"
        resize_image(str(image_path), str(output_path), quality=80, scale=0.5)
    
    print(f"✓ Process completed. Images saved in '{output_dir}'")

if __name__ == '__main__':
    main()
