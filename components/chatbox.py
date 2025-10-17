import gradio as gr

def chatbox(on_submit):
    chatbot = gr.Chatbot(label="DeepSpace Conversation", height=400)
    user_input = gr.Textbox(placeholder="Type your message here...", label="Your Message")
    send_btn = gr.Button("Send")

    # Connect input & button to callback
    send_btn.click(on_submit, inputs=[user_input, chatbot], outputs=chatbot)
    user_input.submit(on_submit, inputs=[user_input, chatbot], outputs=chatbot)

    return chatbot, user_input
