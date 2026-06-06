import os
import uuid
import qrcode
from PIL import Image
from pyzbar.pyzbar import decode

def txt_to_QR(temp):

    # check output folder or create folder
    os.makedirs("output", exist_ok=True)

    # Create a random subfolder
    folder_name = str(uuid.uuid4())[:8]
    save_dir = os.path.join("output", folder_name)
    os.makedirs(save_dir)

    # Read the file
    with open(temp, "r", encoding="utf-8") as f:
        data = f.read()
    
    # divide it into small sections
    chunk_size = 2200
    for i in range(0, len(data), chunk_size):
        chunk = data[i:i + chunk_size]
        # generate qr with chunks
        img = qrcode.make(chunk)
        img.save(os.path.join(save_dir, f"qr_part_{i // chunk_size + 1}.png"))
    
    # message of completion
    print(f"QR codes saved in: {save_dir}")

def QR_to_file(drct):
    # create list of png file in path directory in sorted order
    files = sorted([f for f in os.listdir(drct) if f.endswith(".png")])

    combined_text = "" # ans string

    for file in files:
        path = os.path.join(drct, file)
        # converts QR to string
        result = decode(Image.open(path))
        combined_text += result[0].data.decode("utf-8")

    with open("recovered.txt", "w", encoding="utf-8") as file:
        file.write(combined_text)
    
    # message of completion  
    print("Recovered text saved to recovered.txt")


# main
# txt_to_QR('big_example.txt')
