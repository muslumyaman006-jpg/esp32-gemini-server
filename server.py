import asyncio
import websockets
import os
from google import genai

# Gemini API Anahtarını Tanımla
GEMINI_API_KEY = "AQ.Ab8RN6J7F2m0NGwnvAY1QTg113pK9y6jmRVGa5PbY9T6NKfwVA"
client = genai.Client(api_key=GEMINI_API_KEY)

async def handle_esp32(websocket, path):
    print("ESP32 sunucuya bağlandı!")
    try:
        async for message in websocket:
            # ESP32'den gelen metin veya ses verisi
            if isinstance(message, str):
                print(f"ESP32'den gelen mesaj: {message}")
                
                # Gemini'ye metni gönderip yanıt alma
                response = client.models.generate_content(
                    model='gemini-2.5-flash',
                    contents=message
                )
                
                reply = response.text
                print(f"Gemini Cevabı: {reply}")
                
                # Cevabı ESP32'ye geri gönder
                await websocket.send(reply)
                
    except websockets.exceptions.ConnectionClosed:
        print("ESP32 bağlantısı kesildi.")

async def main():
    # Sunucuyu tüm yerel ağa açık şekilde 8080 portunda başlat
    server = await websockets.serve(handle_esp32, "0.0.0.0", 8080)
    print("WebSocket Sunucusu 8080 portunda çalışıyor...")
    await server.wait_closed()

if __name__ == "__main__":
    asyncio.run(main())