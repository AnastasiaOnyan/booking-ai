import gradio as gr
import os
import requests


def get_ai_answer(passport_received, guest_message):
    token = os.environ["CLOUDFLARE_API_TOKEN"]

    if passport_received:
        passport_status = "Паспорт получен"
    else:
        passport_status = "Паспорт не получен"

    response = requests.post(
        "https://api.cloudflare.com/client/v4/accounts/3558a2f29661d88da762d06d802e0901/ai/run/@cf/zai-org/glm-4.7-flash",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        json={
            "messages": [
                {
                    "role": "system",
                    "content": (
                    	"Ты помощник гостиницы. "
						"Отвечай гостю кратко и по существу. "
						f"Текущий статус паспорта: {passport_status}. "
						"Если паспорт не получен и гость спрашивает о заселении, "
						"объясни, что сначала необходимо предоставить паспорт, "
						"и обязательно укажи ссылку https://example.xom/passport. "
						"Если паспорт получен и гость спрашивает, что делать дальше, "
						"сообщи, что паспорт принят и следующим этапом будет оплата залога. "
						"Не придумывай другие этапы и условия."
                    ),
                },
                {
                    "role": "user",
                    "content": guest_message,
                },
            ]
        },
    )

    data = response.json()

    return data["result"]["choices"][0]["message"]["content"]


demo = gr.Interface(
    fn=get_ai_answer,
    inputs=[
        gr.Checkbox(label="Паспорт получен"),
        gr.Textbox(label="Сообщение гостя"),
    ],
    outputs=gr.Textbox(label="Ответ ИИ"),
    title="AI-помощник по заселению",
    description="Введите сообщение гостя и текущий статус паспорта.",
)

demo.launch(
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860)),
)