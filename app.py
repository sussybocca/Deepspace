import gradio as gr
from transformers import AutoTokenizer, AutoModelForCausalLM

# Components
from components.chatbox import chatbox
from components.settings_panel import settings_panel
from components.help_panel import help_panel
from components.webgen import generate_web_app

# --------------------
# Load local models
# --------------------
model_paths = {
    "DeepSeek-R1": "models/Deepseek-R1-Distill-Qwen-1.5BB",
    "GPT-Neo-125M": "models/gpt-neo-125m",
    "GPT2-LFM2-8B": "models/gpt2-LFM2-8B-A1B"
}

models = {}
for name, path in model_paths.items():
    tokenizer = AutoTokenizer.from_pretrained(path)
    model = AutoModelForCausalLM.from_pretrained(path)
    models[name] = (tokenizer, model)

# --------------------
# Response Logic
# --------------------
def generate_response(user_input, history, model_choice, temperature, max_tokens, strategy):
    messages = [{"role": "user", "content": user_input}]
    
    if strategy == "Single Model":
        tokenizer, model = models[model_choice]
        inputs = tokenizer.apply_chat_template(
            messages,
            add_generation_prompt=True,
            tokenize=True,
            return_dict=True,
            return_tensors="pt"
        ).to(model.device)
        out = model.generate(**inputs, max_new_tokens=max_tokens, temperature=temperature)
        response = tokenizer.decode(out[0][inputs["input_ids"].shape[-1]:])
    else:  # Combine
        responses = []
        for tokenizer, model in models.values():
            inputs = tokenizer.apply_chat_template(
                messages,
                add_generation_prompt=True,
                tokenize=True,
                return_dict=True,
                return_tensors="pt"
            ).to(model.device)
            out = model.generate(**inputs, max_new_tokens=max_tokens, temperature=temperature)
            responses.append(tokenizer.decode(out[0][inputs["input_ids"].shape[-1]:]))
        response = "\n\n".join(responses)
    
    # If user asks for a website/web app
    if "website" in user_input.lower() or "web app" in user_input.lower():
        response += "\n\n" + generate_web_app(user_input)

    history.append((user_input, response))
    return history, ""

# --------------------
# WebGen Tab Function
# --------------------
def webgen_interface(prompt):
    return generate_web_app(prompt)

# --------------------
# Build UI
# --------------------
with gr.Blocks(css="assets/style.css", theme="default") as demo:
    gr.Markdown("# 🌌 DeepSpace AI — Multi-Model Playground")

    with gr.Tabs():
        # Chat Tab
        with gr.Tab("💬 Chat"):
            model_selector, temperature, max_tokens, strategy = settings_panel()
            chatbot, user_input = chatbox(
                lambda msg, hist: generate_response(msg, hist, model_selector.value, temperature.value, max_tokens.value, strategy.value)
            )

        # WebGen Tab
        with gr.Tab("🌐 Web Generator"):
            gr.Markdown("### Generate a Web App or Website")
            web_prompt = gr.Textbox(placeholder="Describe your website or app...", label="Prompt")
            gen_button = gr.Button("Generate Code")
            web_output = gr.Code(label="Generated HTML/JS Code", language="html")

            gen_button.click(webgen_interface, inputs=web_prompt, outputs=web_output)

        # Settings Tab
        with gr.Tab("⚙️ Settings"):
            model_selector, temperature, max_tokens, strategy = settings_panel()

        # Help/Docs Tab
        with gr.Tab("📖 Docs"):
            help_panel()

demo.launch()
