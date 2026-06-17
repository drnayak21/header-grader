import requests
import argparse


parser = argparse.ArgumentParser(description="My Tool")
parser.add_argument("-u", "--url", required=True, help="Target URL")
args = parser.parse_args()


url = args.url
if not url.startswith("http"):
    url = "https://" + url


response = requests.get(url)



HEADERS_TO_CHECK = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permission-Policy"
]



score = 0
for header in HEADERS_TO_CHECK:
    if header in response.headers:
        print(f"{header}: Present")
        score += 1
    else:
        print(f"{header}: Missing")

print(f"Score: {score} / 6 ")

if score == 6:
    print("A+")
elif score == 5:
    print("A")
elif score == 4:
    print("B")
elif score == 3:
    print("C")
elif score == 2:
    print("D")
else:
    print("F")
