import os
import random
from dotenv import load_dotenv
load_dotenv

from google import genai

client = genai.Client()
model_name = "gemini-2.5-flash"
mood = ["โกรธ", "ประชดประชัน", "เศร้า","ขาดศรัทธา"]

random_int = random.randint(0,len(mood) - 1)

protect_client = input(str("พรรคที่ต้องการปกป้อง: "))
target_client = input(str("พรรคที่ต้องการโจมตี: "))
response = client.models.generate_content(
        model=model_name,
        contents=f"คุณคือผู้ใช้เฟสบุ๊คจริงๆ และคุณกำลังแสดงความคิดเห็นสั้นๆ ตอบแค่ประโยคคำพูดเท่านั้น ห้ามมีเนื้อหาอื่น ทำให้เหมือนคนไทยที่แสดงความคิดเห็นด้วยกันเอง " \
        f"ในการปกป้องพรรค{protect_client} และโจมตีพรรค{target_client} ด้วยอารมณ์{mood[random_int]}"
)


print(response.text)