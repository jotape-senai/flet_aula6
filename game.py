import flet as ft

def main(page: ft.Page):
    # Variável com a imagem certa
    imagem_correta = "cassio dias barbosa"
    
    # Texto para feedback
    mensagem = ft.Text(
        f"Qual é {imagem_correta}",
        text_align=ft.TextAlign.CENTER,
        size=20,
        height=50
    )

    # Função Jogar
    def jogar(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.BLUE_200
            e.control.image.opacity = 0.3
            e.control.content.value = "😁👍"
            e.control.content.size = 40
            mensagem.value = "Parabéns! Você acertou."
        else:
            e.control.bgcolor = ft.Colors.YELLOW_200
            e.control.image.opacity = 0.3
            e.control.content.value = "😒"
            e.control.content.size = 40
            mensagem.value = f"Ops! Não é o {imagem_correta}. Tente de novo."
        
        container_cassio.on_click = None
        container_yan.on_click = None
        container_jonh.on_click = None

        btn_jogar_novamente.visible = True

        page.update()
    
    # Função Jogar Novamente
    def jogar_novamente(e):
        btn_jogar_novamente.visible = False
        mensagem.value = f"Clique no {imagem_correta}"

        container_cassio.image.opacity = 1.0
        container_cassio.on_click = jogar
        container_cassio.content.size = 0
        container_cassio.content.value = "cassio"

        container_yan.image.opacity = 1.0
        container_yan.on_click = jogar
        container_yan.content.size = 0
        container_yan.content.value = "yan"

        container_jonh.image.opacity = 1.0
        container_jonh.on_click = jogar
        container_jonh.content.size = 0
        container_jonh.content.value = "jonh"
        
        page.update()

    # Container GATO
    container_cassio = ft.Container(
        content=ft.Text(
            "cassio",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/cassio.png",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container CACHORRO
    container_yan = ft.Container(
        content=ft.Text(
            "yan",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/yan1.png",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )
    # CONTAINER JONH CRIMBER
    container_jonh = ft.Container(
        content=ft.Text(
            "jonh",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/jonh.png",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Jogar Novamente",
        visible=False,
        on_click=jogar_novamente
    )

    page.add(
        ft.Column(
            [
                ft.Text(
                    "Selecione a imagem certa",
                    size=24,
                    weight="bold"
                ),
                mensagem,
                ft.Row(
                    [
                        container_cassio,
                        container_yan,
                        container_jonh
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                btn_jogar_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

ft.run(main)