import gradio as gr
from app import initialize_chatbot

chat = initialize_chatbot()

papers = [
    "Simulating Physics with Computers — Richard Feynman (1982)",
    "Algorithms for Quantum Computation — Peter Shor (1994)",
    "A Fast Quantum Mechanical Algorithm for Database Search — Lov Grover (1996)"
]

welcome_message = """
Hello! Welcome to **Quantum Science AI**.

I'm your research-paper-based quantum science assistant.

I can help you:
- Understand quantum science concepts.
- Explore the three available research papers.
- Explain advanced mathematical and technical concepts.
- Summarize research findings and answer follow-up questions.

Ask me anything related to the available documents!
"""

def chatbot_response(message, history):

    if not message.strip():
        return history, ""

    greetings = [
        "hi", "hii", "hello", "hey",
        "good morning", "good afternoon", "good evening"
    ]

    if message.lower().strip() in greetings:
        answer = (
            "Hello! Welcome to Quantum Science AI. "
            "What would you like to explore about quantum science today?"
        )

    elif message.lower().strip() in ["who are you", "what is your name"]:
        answer = (
            "I'm Quantum Science AI, an intelligent assistant "
            "that answers questions using three selected quantum "
            "science research papers."
        )

    else:
        response = chat.query(
            message,
            min_score=0.20,
            stream=False
        )
        answer = response["answer"]

    history = history or []

    history = history + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": answer}
    ]

    return history, ""

def clear_conversation():
    chat.history.clear()

    return (
        [{"role": "assistant", "content": welcome_message}],
        ""
    )

custom_css = """
.gradio-container {
    background:
        radial-gradient(ellipse at 15% 0%, #24205b 0%, transparent 40%),
        radial-gradient(ellipse at 90% 20%, #172d58 0%, transparent 38%),
        #090d1b !important;
    color: #f1f5f9 !important;
}

#main-header {
    text-align: center;
    padding: 35px 15px 25px;
}

#main-header h1 {
    font-size: 38px;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #67e8f9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

#main-header p {
    color: #a5b4cc;
    font-size: 15px;
}

.panel {
    background: rgba(20, 28, 51, 0.78);
    border: 1px solid rgba(148, 163, 184, 0.18);
    border-radius: 18px;
    padding: 18px;
}

#chatbot {
    border: 1px solid rgba(148, 163, 184, 0.2);
    border-radius: 18px;
}

#send-button {
    background: linear-gradient(100deg, #7c3aed, #2563eb);
    border: none;
    color: white;
    font-weight: 700;
}

#send-button:hover {
    filter: brightness(1.15);
}

footer {
    display: none !important;
}
"""

with gr.Blocks(
    theme=gr.themes.Soft(
        primary_hue="violet",
        secondary_hue="blue",
        neutral_hue="slate"
    ),
    css=custom_css,
    title="Quantum Science AI"
) as demo:

    gr.HTML("""
    <div id="main-header">
        <h1>✦ Quantum Science AI</h1>
        <p>Intelligent research-paper question answering assistant</p>
    </div>
    """)

    with gr.Row():

        with gr.Column(scale=1):

            with gr.Group(elem_classes="panel"):
                gr.Markdown("### ◈ Knowledge Base")
                gr.Markdown("**3 research papers available**")

                for paper in papers:
                    gr.Markdown(f"📄 {paper}")

                gr.Markdown("---")
                gr.Markdown(
                    "Answers are grounded in your available "
                    "research documents."
                )

        with gr.Column(scale=3):

            chatbot = gr.Chatbot(
                value=[{"role": "assistant", "content": welcome_message}],
                height=500,
                elem_id="chatbot",
                show_label=False
                )

            with gr.Row():
                message = gr.Textbox(
                    placeholder="Ask a question about quantum science...",
                    show_label=False,
                    scale=8,
                    container=False
                )

                send = gr.Button(
                    "Send ➤",
                    variant="primary",
                    scale=1,
                    elem_id="send-button"
                )

            clear = gr.Button("Clear conversation")
            
    message.submit(
        chatbot_response,
        inputs=[message, chatbot],
        outputs=[chatbot, message]
    )

    send.click(
        chatbot_response,
        inputs=[message, chatbot],
        outputs=[chatbot, message]
    )

    clear.click(
    clear_conversation,
    outputs=[chatbot, message]
    )

if __name__ == "__main__":
    try:
        demo.launch()
    finally:
        chat.retriever.database.client.close()
        print("Weaviate connection closed.")