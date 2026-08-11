from flask import Flask
import socket
import platform
from datetime import datetime

app = Flask(__name__)

@app.route("/")
def home():
    hostname = socket.gethostname()
    operating_system = platform.system()
    python_version = platform.python_version()
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>Server Status Dashboard</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                background: #f4f6f8;
                text-align: center;
                padding: 50px;
            }}

            .container {{
                background: white;
                max-width: 600px;
                margin: auto;
                padding: 30px;
                border-radius: 12px;
                box-shadow: 0 4px 15px rgba(0,0,0,0.1);
            }}

            h1 {{
                color: #222;
            }}

            .status {{
                color: green;
                font-size: 24px;
                font-weight: bold;
            }}

            .info {{
                text-align: left;
                margin-top: 25px;
                line-height: 2;
            }}
        </style>
    </head>

    <body>
        <div class="container">

            <h1>Server Status Dashboard</h1>

            <p class="status">🟢 Server is Running</p>

            <div class="info">
                <p><strong>Hostname:</strong> {hostname}</p>
                <p><strong>Operating System:</strong> {operating_system}</p>
                <p><strong>Python Version:</strong> {python_version}</p>
                <p><strong>Server Time:</strong> {current_time}</p>
            </div>

        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)