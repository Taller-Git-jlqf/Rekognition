import boto3, sys

# Copia aquí tus llaves temporales del usuario IAM
AWS_ACCESS_KEY_ID = ""
AWS_SECRET_ACCESS_KEY = ""
REGION = "us-east-1"

if len(sys.argv) < 2:
    print("Uso: python faces.py <imagen.jpg>")
    sys.exit(1)

img_path = sys.argv[1]

# Cliente Rekognition
client = boto3.client(
    "rekognition",
    aws_access_key_id=AWS_ACCESS_KEY_ID,
    aws_secret_access_key=AWS_SECRET_ACCESS_KEY,
    region_name=REGION
)

# Leer imagen local
with open(img_path, "rb") as f:
    img_bytes = f.read()

# Detectar rostros
resp = client.detect_faces(Image={"Bytes": img_bytes}, Attributes=["ALL"])

for i, face in enumerate(resp["FaceDetails"], start=1):
    print(f"Rostro #{i} (confianza {face['Confidence']:.1f}%)")
    print("-" * 50)

    # Edad y género
    print(f"  Edad estimada: {face['AgeRange']['Low']} - {face['AgeRange']['High']} años")
    if "Gender" in face:
        print(f"  Género: {face['Gender']['Value']} ({face['Gender']['Confidence']:.1f}%)")

    # Emociones
    print("  Emociones más probables:")
    for emo in face["Emotions"]:
        print(f"    - {emo['Type']} ({emo['Confidence']:.1f}%)")

    # Rasgos adicionales
    print(f"  Sonrisa: {face['Smile']['Value']} ({face['Smile']['Confidence']:.1f}%)")
    print(f"  Ojos abiertos: {face['EyesOpen']['Value']} ({face['EyesOpen']['Confidence']:.1f}%)")
    print(f"  Boca abierta: {face['MouthOpen']['Value']} ({face['MouthOpen']['Confidence']:.1f}%)")
    print(f"  Lentes: {face['Eyeglasses']['Value']} ({face['Eyeglasses']['Confidence']:.1f}%)")
    print(f"  Lentes de sol: {face['Sunglasses']['Value']} ({face['Sunglasses']['Confidence']:.1f}%)")
    print(f"  Barba: {face['Beard']['Value']} ({face['Beard']['Confidence']:.1f}%)")
    print(f"  Bigote: {face['Mustache']['Value']} ({face['Mustache']['Confidence']:.1f}%)")

print("Análisis terminado.")
