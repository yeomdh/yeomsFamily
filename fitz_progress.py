import fitz  # PyMuPDF
import os
from tqdm import tqdm  # 진행 상태 표시줄 라이브러리

def convert_pdf_to_png(pdf_path, output_folder):
    # PDF 파일 열기
    doc = fitz.open(pdf_path)
    
    # 출력 폴더가 없으면 생성
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    # PDF의 각 페이지를 순회하며 이미지로 변환 (tqdm으로 진행 상태 표시)
    for page_num in tqdm(range(len(doc)), desc="Converting pages"):
        page = doc.load_page(page_num)  # 페이지 객체 로드
        pix = page.get_pixmap()  # 페이지를 이미지로 변환
        output_path = os.path.join(output_folder, f"page_{page_num + 1}.png")
        pix.save(output_path)  # 이미지 파일로 저장
        # print(f"Saved {output_path}")
    
    # PDF 파일 닫기
    doc.close()

# 사용 예
pdf_path = 'pajuYeom.pdf'  # PDF 파일 경로
output_folder = '.\\assets\\'  # 이미지를 저장할 폴더
convert_pdf_to_png(pdf_path, output_folder)
