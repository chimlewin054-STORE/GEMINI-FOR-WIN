import os  # <-- הוספנו את os כדי לנהל את נתיב שמירת הנתונים
import webview
from webview.menu import Menu, MenuAction
import time
import sys

GEMINI_LOGO_BASE64 = "data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNCAyNCIgd2lkdGg9IjEwMCIgaGVpZ2h0PSIxMDAiPjxwYXRoIGZpbGw9IiM3YmFmZjkiIGQ9Ik0xMiwwIEMxMiw2LjYzIDE3LjM3LDEyIDI0LDEyIEMxNy4zNywxMiAxMiwxNy4zNyAxMiwyNCBDMTIsMTcuMzcgNi42MywxMiAwLDEyIEM2LjYzLDEyIDEyLDYuNjMgMTIsMFoiLz48L3N2Zz4="

def create_new_tab():
    webview.create_window(
        title='Gemini Desktop App - New Tab', 
        url='https://gemini.google.com',
        width=1000, 
        height=700,
        resizable=True
    )

def main():
    splash_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                background-color: #131314;
                color: white;
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                display: flex;
                flex-direction: column;
                justify-content: center;
                align-items: center;
                height: 100vh;
                margin: 0;
                overflow: hidden;
                user-select: none;
            }}
            img {{
                width: 120px;
                height: auto;
                margin-bottom: 20px;
            }}
            h1 {{
                font-size: 28px;
                margin: 5px 0;
                font-weight: 400;
                letter-spacing: 1px;
            }}
            p {{
                font-size: 14px;
                color: #8e918f;
                margin-top: 30px;
            }}
        </style>
    </head>
    <body>
        <img src="{GEMINI_LOGO_BASE64}" alt="Gemini">
        <h1>Gemini Google</h1>
        <p>פותח על ידי חיים</p>
    </body>
    </html>
    """
    
    splash_window = webview.create_window(
        title='Loading...', 
        html=splash_html, 
        width=500, 
        height=400, 
        frameless=True,
        easy_drag=True
    )

    def start_app():
        time.sleep(2)
        
        main_window = webview.create_window(
            title='Gemini Desktop App', 
            url='https://gemini.google.com',
            width=1000, 
            height=700,
            resizable=True
        )
        
        splash_window.destroy()

    menu_items = [
        Menu(
            'אפשרויות',
            [
                MenuAction('➕ טאב חדש (New Tab)', create_new_tab)
            ]
        )
    ]
    
    # 1. מגדירים נתיב לתיקייה בשם "gemini_data" שתיווצר בדיוק איפה שהקובץ שלך נמצא
    app_data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gemini_data')
    
    # 2. מפעילים את pywebview עם פקודה לשמור עוגיות (Cookies) בתיקייה הזו
    webview.start(
        start_app, 
        menu=menu_items,
        private_mode=False,        # ביטול מצב "גלישה בסתר"
        storage_path=app_data_path # המקום שבו יישמרו פרטי ההתחברות
    )

if __name__ == '__main__':
    main()