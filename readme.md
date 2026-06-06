# QRtimes.py

`QRtimes.py` is a Python script designed to convert text into multiple QR codes and then recover the original text from those QR codes. This tool is useful for securely splitting large files or texts into smaller, manageable QR code segments and reassembling them later.

## Installation

1. **Python 3.x**: Ensure you have Python 3.x installed on your system.
2. **Dependencies**:
    - `qrcode`
    - `Pillow` (PIL)
    - `pyzbar`

You can install the dependencies using pip:

```sh
pip install qrcode[pil] pyzbar
```

## Usage

### Encoding Text to QR Codes

To convert a text file into multiple QR codes, run the script with the path to the input text file:

```sh
python QRtimes.py 'path/to/big_example.txt'
```

This will generate QR code images in the `output` directory.

### Decoding QR Codes to Recover Text

To recover the original text from the generated QR code images, use the `QR_to_file` function. Run the script with the path to the directory containing the QR code images:

```sh
python QRtimes.py 'path/to/output_directory'
```

This will create a file named `recovered.txt` in the current directory containing the recovered text.

## Example

1. **Encoding**:
    ```sh
    python QRtimes.py 'example.txt'
    ```

2. **Decoding**:
    ```sh
    python QRtimes.py 'output_directory'
    ```

## Notes

- Ensure that the input text file is not too large to be handled by the chunk size (default is 2200 characters).
- The script creates random subfolders in the `output` directory for each run to avoid conflicts.
- Error handling is included to manage exceptions during file operations and QR code generation.