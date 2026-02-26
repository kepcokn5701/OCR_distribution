import os
import re
import cv2
import easyocr
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class NameplateOCRApp:
    def __init__(self, root):
        self.root = root
        self.root.title("변압기 명판 OCR 프로토타입")
        self.root.geometry("900x600")

        # 모델 경로 설정 (프로그램 폴더 내 models 폴더)
        self.model_dir = os.path.join(os.getcwd(), "models")
        if not os.path.exists(self.model_dir):
            os.makedirs(self.model_dir)

        # OCR 엔진 로드
        print("OCR 모델 로드 중... 잠시만 기다려주세요.")
        self.reader = easyocr.Reader(['ko', 'en'], gpu=False, model_storage_directory=self.model_dir)
        self.setup_ui()

    def setup_ui(self):
        btn_frame = tk.Frame(self.root)
        btn_frame.pack(side="top", pady=10)

        tk.Button(btn_frame, text="1. 사진 선택", command=self.load_image).pack(side="left", padx=10)
        tk.Button(btn_frame, text="2. 제원 추출", command=self.run_ocr, bg="blue", fg="white").pack(side="left", padx=10)

        self.canvas = tk.Canvas(self.root, bg="lightgray", width=400, height=400)
        self.canvas.pack(side="left", padx=20, pady=20)

        self.res_txt = tk.Text(self.root, width=40, height=20)
        self.res_txt.pack(side="right", padx=20, pady=20)

    def load_image(self):
        self.file_path = filedialog.askopenfilename()
        if self.file_path:
            img = Image.open(self.file_path)
            img.thumbnail((400, 400))
            self.photo = ImageTk.PhotoImage(img)
            self.canvas.create_image(200, 200, image=self.photo)

    def run_ocr(self):
        if not hasattr(self, 'file_path'): return
        results = self.reader.readtext(self.file_path, detail=0)
        full_text = "\n".join(results)
        self.res_txt.delete("1.0", tk.END)
        self.res_txt.insert(tk.END, full_text)

if __name__ == "__main__":
    root = tk.Tk()
    app = NameplateOCRApp(root)
    root.mainloop()