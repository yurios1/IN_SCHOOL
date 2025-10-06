import flet as ft

def main(page: ft.Page):
    # Configurações iniciais da janela
    page.title = "Lista de Tarefas (To-Do List)"
    page.window_width = 400
    page.window_height = 500
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # Função que será chamada quando o botão de adicionar for clicado
    def adicionar_tarefa_clicado(e):
        nova_tarefa_texto = txt_nova_tarefa.value
        
        if nova_tarefa_texto:
            coluna_tarefas.controls.append(ft.Checkbox(label=nova_tarefa_texto))
            
            txt_nova_tarefa.value = ""
            
            txt_nova_tarefa.focus()
            
            page.update()

    
    # Campo de texto para o usuário digitar a nova tarefa
    txt_nova_tarefa = ft.TextField(
        label="Digite uma nova tarefa...", 
        expand=True,
        on_submit=adicionar_tarefa_clicado
    )

    # Botão para adicionar tarefa
    btn_adicionar = ft.FloatingActionButton(
        icon=ft.Icons.ADD, 
        on_click=adicionar_tarefa_clicado,
        tooltip="Adicionar Tarefa"
    )

    coluna_tarefas = ft.Column()

    # Adiciona os componentes na página
    page.add(
        ft.Row(
            controls=[
                txt_nova_tarefa,
                btn_adicionar,
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN
        ),
        coluna_tarefas
    )

if __name__ == "__main__":
    ft.app(target=main)