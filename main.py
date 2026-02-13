import flet as ft

def main(page: ft.Page):
    def clicou(e):
        page.add(
            ft.Text(f"clicou no container: {e.control.content.value}")
        )

    def passou(e):
            page.add(
                ft.Text("passou sobre o container")
            )
    page.title = "aula 6: "
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.scroll= ft.ScrollMode.ADAPTIVE

    page.add(
        ft.Container(
        content=ft.Text(
            "container com padding, margin e borda",
            color="while",
            weight="bold"
        ),
        bgcolor="lightblue",
        padding=20,
        margin=15,
        border=ft.Border.all(8,ft.Colors.BLACK),
        border_radius=10,
        width=200,
        height=200,
        on_click=clicou,
        on_hover=passou,
        image=ft.DecorationImage(
             src="images/ekipe_rozeta.jpg",
             fit=ft.BoxFit.COVER
            )
        )
    )

ft.run(main)