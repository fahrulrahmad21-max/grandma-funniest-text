LINE = "Hi dear, I liked your photo 14 times because the heart kept moving. Who is this Wi-Fi man and why is he in my house?"
import os
os.makedirs("/output", exist_ok=True)
open("/output/entry.txt", "w", encoding="utf-8").write(LINE)
