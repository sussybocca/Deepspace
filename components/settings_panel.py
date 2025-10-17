import gradio as gr

def settings_panel():
    with gr.Accordion("⚙️ Settings", open=False):
        model_selector = gr.Dropdown(
            ["DeepSeek-R1", "GPT-Neo-125M", "GPT2-LFM2-8B"],
            label="Model",
            value="DeepSeek-R1"
        )
        temperature = gr.Slider(
            minimum=0.0, maximum=2.0, value=1.0, step=0.1,
            label="Creativity (Temperature)"
        )
        max_tokens = gr.Slider(
            minimum=50, maximum=500, value=200, step=10,
            label="Response Length (Tokens)"
        )
        strategy = gr.Radio(
            ["Single Model", "Combine Outputs"],
            value="Combine Outputs",
            label="Response Strategy"
        )
    return model_selector, temperature, max_tokens, strategy
