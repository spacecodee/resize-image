# Resize Image - Image Resizing Script

Python script to resize images to 50% of original size with 80% quality in JPG format.

## 📋 Requirements

- Python 3.7 or higher
- Windows, Linux, or macOS

## 🚀 Installation and Setup

### On Windows (Recommended)

1. **Run the setup script:**
   ```powershell
   .\setup.bat
   ```
   
   This will:
   - Create a virtual environment (`venv`)
   - Activate the environment
   - Install dependencies (Pillow)

### Manual setup on Windows

If you prefer to do it step by step:

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate.bat

# Install dependencies
pip install -r requirements.txt
```

### On Linux/macOS

```bash
chmod +x setup.sh
./setup.sh
```

## 📁 Project Structure

```
resize-image/
├── resize_images.py      # Main script
├── requirements.txt      # Dependencies
├── setup.bat            # Setup script (Windows)
├── setup.sh             # Setup script (Linux/Mac)
├── img-to-resize/       # Input folder (place your images here)
└── resized-img/         # Output folder (processed images)
```

## 💻 Usage

### 1. Add your images
Copy the images you want to resize to the `img-to-resize/` folder

### 2. Run the script

**With virtual environment activated:**
```powershell
python resize_images.py
```

**Or run directly without activating (Windows):**
```powershell
venv\Scripts\python.exe resize_images.py
```

### 3. Get your results
The resized images will be in `resized-img/`

## 🎯 Features

- **Resizing**: Reduces images to 50% of original size
- **Compression**: JPG with 80% quality
- **Supports multiple formats**: JPG, PNG, BMP, GIF, WebP, HEIC, HEIF
- **Better interpolation**: Uses LANCZOS for better quality
- **Transparency handling**: Converts PNGs with transparency to white JPG
- **Detailed information**: Shows dimensions and file size

## ⚙️ Customizable Parameters

If you want to change the reduction percentage or quality, edit `resize_images.py`:

```python
resize_image(str(image_path), str(output_path), quality=80, scale=0.5)
#                                              ^^^^ quality percentage
#                                                         ^^^^ size percentage (0.5 = 50%)
```

Examples:
- `scale=0.75` → 75% of size
- `quality=90` → 90% JPG quality
- `quality=70` → 70% JPG quality

## 📦 Dependencies

- **Pillow**: Image processing library
- **pillow-heif**: Support for HEIC/HEIF formats

## ✅ Next Steps

1. Copy this directory to your Windows machine
2. Run `setup.bat`
3. Copy your images to `img-to-resize/`
4. Run `python resize_images.py`
5. Check the results in `resized-img/`!

## 🐛 Troubleshooting

### Error: "python: command not found"
- Make sure Python is installed and added to PATH
- Or use: `py -m venv venv`

### Virtual environment won't activate
- Try: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`
- Then: `venv\Scripts\Activate.ps1` (on PowerShell)

### Pillow won't install
- Update pip: `python -m pip install --upgrade pip`
- Then try again: `pip install -r requirements.txt`

## 📝 License

Free for personal and commercial use

