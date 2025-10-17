import gradio as gr

def help_panel():
    with gr.Accordion("❓ Help & Documentation", open=False):
        with gr.Tab("Overview"):
            gr.Markdown("""
            Welcome to **DeepSpace** 🚀  
            This AI combines multiple models to give you advanced responses.
            """)
        with gr.Tab("Settings Guide"):
            gr.Markdown("""
            - **Temperature** → Higher = more creative, Lower = more focused  
            - **Max Tokens** → Controls response length  
            - **Model Selector** → Pick which AI you want to use  
            - **Response Strategy** → Single = one model, Combine = all models
            """)
        with gr.Tab("Tips"):
            gr.Markdown("""
            - Try asking coding, writing, or creative tasks  
            - Use 'generate a website' or 'make a web app' for instant code  
            - For debugging help, describe the problem clearly
            """)
