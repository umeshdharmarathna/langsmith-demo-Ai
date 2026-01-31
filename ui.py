# import gradio as gr
#
# from app import execute_graph
#
#
# def chat(query):
#     return execute_graph(query)
#
# ui = gr.Interface(
#     fn=chat,
#     inputs=[gr.Textbox(lines=2 , placeholder="What do you want me to do?",)], #ask about me
#     title="C Clarke & Umesh's personal Assistant",
#     description="Type anything you like"
# )
#
# ui = gr.Interface()



import gradio as gr
from app import execute_graph

def chat(query):
    return execute_graph(query)

# Mehi outputs=["text"] kiyana kotasa add karanna
ui = gr.Interface(
    fn=chat,
    inputs=[gr.Textbox(lines=2, placeholder="What do you want me to do?")],
    outputs=["text"],  # <--- Me peliya thama adu
    title="C Clarke & Umesh's personal Assistant",
    description="Type anything you like"
)

# Anthima peliye ayeth ui = gr.Interface() kiyala thiyena eka makala danna.
# Eka nisa oyage settings reset wenawa.
# E wenuwata meka danna:
ui.launch()