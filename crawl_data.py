import os
import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By

# ========================
# CONFIG
# ========================
URL = "https://www.topcv.vn/viec-lam"
OUTPUT_FOLDER = "data_jobs"

# ========================
# CREATE FOLDER
# ========================
if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)

# ========================
# INIT DRIVER
# ========================
driver = webdriver.Chrome()
driver.get(URL)

print("Đang load trang...")
time.sleep(5)

# ========================
# SCROLL LOAD DATA
# ========================
for i in range(3):
    print(f"Scroll lần {i+1}")
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

# ========================
# CRAWL DATA
# ========================
jobs = driver.find_elements(By.CLASS_NAME, "feature-job-item")

print("Số job tìm được:", len(jobs))

data = []

for job in jobs:
    try:
        title = job.find_element(By.CLASS_NAME, "job_title").text
        company = job.find_element(By.CLASS_NAME, "company-name").text
        location = job.find_element(By.CLASS_NAME, "text_ellipsis").text

        data.append({
            "title": title,
            "company": company,
            "location": location
        })

    except Exception as e:
        print("Lỗi parse:", e)

driver.quit()

print(f"Đã crawl {len(data)} jobs")

# ========================
# SAVE FILE
# ========================
if data:
    df = pd.DataFrame(data)

    csv_path = os.path.join(OUTPUT_FOLDER, "jobs.csv")
    json_path = os.path.join(OUTPUT_FOLDER, "jobs.json")

    df.to_csv(csv_path, index=False, encoding="utf-8-sig")
    df.to_json(json_path, orient="records", force_ascii=False, indent=4)

    print("Đã lưu file:")
    print(" -", csv_path)
    print(" -", json_path)
else:
    print("Không có dữ liệu")