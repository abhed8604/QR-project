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
    total_parts = (len(data) + chunk_size - 1) // chunk_size
    for i in range(0, len(data), chunk_size):
        chunk = data[i : i + chunk_size]
        # generate qr with chunks
        part_number = i // chunk_size + 1
        # we are using | as placeholder to later split it with it
        payload = f"{part_number}|{total_parts}|{chunk}"
        img = qrcode.make(payload)
        img.save(os.path.join(save_dir, f"qr_part_{part_number}.png"))

    # message of completion
    print(f"QR codes saved in: {save_dir}")


def QR_to_file(dict):
    lst = []
    files = os.listdir(dict)
    for file in files:
        path = os.path.join(dict, file)
        result = decode(Image.open(path))
        lst.append(result[0].data.decode("utf-8").split("|", 2))
    lst.sort(key=lambda x: int(x[0]))
    print(lst)
    combined_text = ""
    i = 1
    try:
        for li in lst:
            if int(li[0]) == i:
                combined_text += li[2]
                i += 1
            else:
                print(li)
                raise Exception
        if int(lst[0][2]) != i:
            raise Exception
        with open("recovered.txt", "w", encoding="utf-8") as file:
            file.write(combined_text)

        # message of completion
        print("Recovered text saved to recovered.txt")

    except Exception:
        print("File Missing, Execution stoped")


# main
# txt_to_QR("example.txt")
# QR_to_file("path")
