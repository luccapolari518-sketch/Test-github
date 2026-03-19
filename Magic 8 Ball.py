import flet as ft
import random

def main(page: ft.Page):
    answers = ["YES", "NO", "MAYBE", "LATER"]
    
    def ask(e):
        answer = random.choice(answers)
        result.value = f" 8-Ball: {answer}"
        page.update()
    
    page.title = "Magic 8-Ball"
    
    question = ft.TextField(label="Ask yes/no:", width=300)
    button = ft.ElevatedButton("ASK", on_click=ask)
    result = ft.Text("Ask a question...", size=24)
    
    page.add(question, button, result)
    
ft.run(main)

