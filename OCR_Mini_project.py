import requests
import time

# Replace with your actual values
subscription_key = "CorGlmROhYXyjelNY0JQavVc1LP4eAv3nWUzI4SvS89fXis81nymJQQJ99BHACqBBLyXJ3w3AAAFACOG5Ev7"
endpoint = "https://ai-vision-api.cognitiveservices.azure.com/"
ocr_url = endpoint + "vision/v3.2/read/analyze"

image_path = "sample.jpg"
output_file = "output.txt"   # file where we save the text

# Send image to OCR API
with open(image_path, "rb") as f:
    headers = {"Ocp-Apim-Subscription-Key": subscription_key,
               "Content-Type": "application/octet-stream"}
    resp = requests.post(ocr_url, headers=headers, data=f.read())

# Get the operation location (where results will be available)
operation_url = resp.headers["Operation-Location"]

# Wait a bit for OCR to finish
print("Processing image...")
time.sleep(5)

# Get the results
result = requests.get(operation_url, headers={"Ocp-Apim-Subscription-Key": subscription_key}).json()

# Open file for writing
with open(output_file, "w", encoding="utf-8") as f:
    if "analyzeResult" in result:
        for readResult in result["analyzeResult"]["readResults"]:
            for line in readResult["lines"]:
                print(line["text"])      # print to console
                f.write(line["text"] + "\n")  # save to file
        print(f"\n✅ Text saved to {output_file}")
    else:
        print("No text found")
