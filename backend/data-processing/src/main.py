"""
Content Processing Service — Worker #5
Đọc sách giáo khoa (ảnh/PDF) → Gemini Vision → JSON → push vào Content API.
"""

import os
from dotenv import load_dotenv

load_dotenv()

CONTENT_API_URL = os.getenv("CONTENT_API_URL", "http://content-api:8000")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")


def main():
    print("Content Processing Service started.")
    print(f"Content API URL: {CONTENT_API_URL}")
    # TODO: Khởi tạo Redis consumer để nhận job OCR
    # TODO: Kết nối Gemini API
    # TODO: Lắng nghe queue và xử lý


if __name__ == "__main__":
    main()
