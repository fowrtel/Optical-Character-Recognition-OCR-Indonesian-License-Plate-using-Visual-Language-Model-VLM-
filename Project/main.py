import os
import base64
import pandas as pd

from openai import OpenAI
from tqdm import tqdm

from cer import calculate_cer

# =====================================
# LM Studio
# =====================================

client = OpenAI(
    base_url="http://127.0.0.1:1234/v1",
    api_key="lm-studio"
)

# Ganti sesuai nama model di LM Studio
MODEL_NAME = "qwen/qwen2.5-vl-7b"

IMAGE_FOLDER = "Project/dataset/images/test"
LABEL_FOLDER = "Project/dataset/labels/test"
CLASS_FILE = "Project/dataset/classes.names"

OUTPUT_CSV = "results.csv"

PROMPT = """
What is the license plate number shown in this image?

Respond only with the plate number.
"""

# =====================================


def load_classes():

    with open(CLASS_FILE, "r") as f:

        return [x.strip() for x in f.readlines()]


CLASSES = load_classes()


def get_ground_truth(image_name):

    label_name = image_name.replace(".jpg", ".txt")

    label_path = os.path.join(LABEL_FOLDER, label_name)

    if not os.path.exists(label_path):

        return ""

    chars = []

    with open(label_path) as f:

        for line in f:

            data = line.strip().split()

            class_id = int(data[0])

            x_center = float(data[1])

            chars.append((x_center, CLASSES[class_id]))

    chars.sort(key=lambda x: x[0])

    plate = "".join([c for _, c in chars])

    return plate


def encode_image(image_path):

    with open(image_path, "rb") as f:

        return base64.b64encode(f.read()).decode()


def predict_plate(image_path):

    image = encode_image(image_path)

    response = client.chat.completions.create(

        model=MODEL_NAME,

        temperature=0,

        messages=[
            {
                "role": "user",
                "content": [

                    {
                        "type": "text",
                        "text": PROMPT
                    },

                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image}"
                        }
                    }

                ]
            }
        ]

    )

    prediction = response.choices[0].message.content

    prediction = prediction.upper()

    prediction = prediction.replace(" ", "")

    prediction = prediction.replace("\n", "")

    prediction = prediction.replace("-", "")

    return prediction


def main():

    files = sorted(os.listdir(IMAGE_FOLDER))

    results = []

    for file in tqdm(files):

        if not file.lower().endswith((".jpg", ".png", ".jpeg")):

            continue

        image_path = os.path.join(IMAGE_FOLDER, file)

        gt = get_ground_truth(file)

        try:

            pred = predict_plate(image_path)

        except Exception as e:

            print(e)

            pred = ""

        cer = calculate_cer(gt, pred)

        print("----------------------------------------")
        print(file)
        print("GT :", gt)
        print("PR :", pred)
        print("CER:", cer)

        results.append({

            "image": file,
            "ground_truth": gt,
            "prediction": pred,
            "CER_score": cer

        })

    df = pd.DataFrame(results)

    df.to_csv(OUTPUT_CSV, index=False)

    print("\nSelesai!")

    print("Hasil disimpan ke", OUTPUT_CSV)


if __name__ == "__main__":

    main()