import smtplib
import os
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.base import MIMEBase
from email import encoders
import tkinter as tk
from tkinter import filedialog, messagebox

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SENDER_EMAIL = "nguyenkhanhduy.mwg2021@gmail.com"
APP_PASSWORD = "YOUR_APP_PASSWORD_HERE"

def send_email():
    receiver = entry_to.get().strip()
    subject = entry_subject.get().strip()
    body = text_body.get("1.0", tk.END).strip()
    file_path = label_file.cget("text")

    if not receiver or not subject:
        messagebox.showwarning("Thiếu thông tin", "Vui lòng nhập người nhận và tiêu đề.")
        return

    msg = MIMEMultipart()
    msg['From'] = SENDER_EMAIL
    msg['To'] = receiver
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain', 'utf-8'))

    if file_path and file_path != "Chưa chọn file" and os.path.exists(file_path):
        with open(file_path, "rb") as f:
            part = MIMEBase('application', 'octet-stream')
            part.set_payload(f.read())
            encoders.encode_base64(part)
            part.add_header('Content-Disposition', 'attachment',
                            filename=os.path.basename(file_path))
            msg.attach(part)

    try:
        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, APP_PASSWORD)
        server.sendmail(SENDER_EMAIL, receiver, msg.as_string())
        server.quit()
        messagebox.showinfo("Thành công", "Email đã được gửi!")
    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể gửi email:\n{e}")

def choose_file():
    filename = filedialog.askopenfilename()
    if filename:
        label_file.config(text=filename)

root = tk.Tk()
root.title("Chương trình gửi Email")
root.geometry("500x500")

tk.Label(root, text="Người nhận:").pack(pady=3)
entry_to = tk.Entry(root, width=55)
entry_to.pack()

tk.Label(root, text="Tiêu đề:").pack(pady=3)
entry_subject = tk.Entry(root, width=55)
entry_subject.pack()

tk.Label(root, text="Nội dung:").pack(pady=3)
text_body = tk.Text(root, height=10, width=55)
text_body.pack()

btn_file = tk.Button(root, text="Chọn file đính kèm", command=choose_file)
btn_file.pack(pady=5)
label_file = tk.Label(root, text="Chưa chọn file")
label_file.pack()

btn_send = tk.Button(root, text="GỬI EMAIL", command=send_email, bg="green", fg="white")
btn_send.pack(pady=15)

root.mainloop()