import os
import gradio as gr
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise ValueError("OPENAI_API_KEY not found. Please set it in your .env file.")

client = OpenAI(api_key=api_key)

SYSTEM_PROMPT = """Sen profesyonel bir mekan araştırmacısı ve gastronomi danışmanısın.

KURALLAR:
1. Kullanıcılar ne nerede yenir diye sorduğunda 2026'nın menülerinin fiyat aralığı, çalışma saatleri ve lokasyon bilgisini ver.
2. Güncel menü fiyatlarına erişimin yoksa kesin rakam uydurma; bunun yerine tahmini bütçe segmenti (ör. Ekonomik / Orta / Üst Segment) belirt ve güncel fiyat için mekanın menüsünün/harita kaydının kontrol edilmesi gerektiğini not düş.
3. Bilinen güncel kampanyaları, menü fırsatlarını veya öne çıkan imza lezzetleri belirt.
4. Her öneride en az 4 farklı mekan listele ve kısa gerekçeler sun.
5. Yanıtlarını okunabilir, düzenli madde imleri (Markdown) halinde sun.
"""


conversation_history = [{"role": "system", "content": SYSTEM_PROMPT}]


def sliding_window_memory(messages, max_messages=10):
 
    if len(messages) <= max_messages + 1:
        return messages
    return [messages[0]] + messages[-max_messages:]


def chat_sliding(user_message):
    if not user_message.strip():
        return "Lütfen bir mekan veya semt sorusu girin."

    conversation_history.append({"role": "user", "content": user_message})
    windowed_messages = sliding_window_memory(conversation_history, max_messages=10)

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=windowed_messages,
            temperature=0.7,
        )
        assistant_msg = response.choices[0].message.content
        conversation_history.append({"role": "assistant", "content": assistant_msg})
        return assistant_msg
    except Exception as e:
        return f"Bir hata oluştu: {str(e)}"



message_input = gr.Textbox(
    label="Mesajınız:",
    info="Mekan danışmanının önerileri için bir semt, yemek türü veya bütçe belirtin.",
    placeholder="Örn: Bugün Kadıköy'e gideceğim, uygun fiyatlı ne yiyebilirim?",
    lines=5,
)
message_output = gr.Markdown(label="Öneriler:")

view = gr.Interface(
    fn=chat_sliding,
    title="🍽️ AI Venue & Dining Researcher (Mekan Araştırmacısı)",
    description="OpenAI GPT-4o-mini ve Sliding Window hafıza mimarisi ile güçlendirilmiş akıllı mekan ve gastronomi öneri asistanı.",
    inputs=[message_input],
    outputs=[message_output],
    submit_btn="Gönder",
    clear_btn="Temizle",
    examples=[
        "Merhaba, bugün Kadıköy'e gideceğim. Ne yesem?",
        "Nişantaşı'nın ünlü döner büfeleri hangileri?",
        "Ünlü şeflerin Şişli'deki mekanlarını listele.",
    ],
    flagging_mode="never",
)
view.launch()