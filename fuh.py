import flet as ft

email_field = ft.TextField(
    width=250,
    height=50,
    hint_text="Correo electronico",
    color=ft.Colors.BLACK,
    border="underline",
    prefix_icon=ft.Icons.EMAIL,
)

password_field = ft.TextField(
    width=250,
    height=50,
    hint_text="Contraseña",
    color=ft.Colors.BLACK,
    password=True,
    can_reveal_password=True,
    border="underline",
    prefix_icon=ft.Icons.LOCK,
)

VALID_EMAIL = "SOYELMEJOR@GMAIL.COM"
VALID_PASSWORD = "123"


def open_no_data_page(page, title):
    page.controls.clear()
    page.add(
        ft.Column(
            [
                ft.Text(title, size=28, weight="bold"),
                ft.Text("No se encontraron datos", size=20),
                ft.ElevatedButton("Volver", on_click=lambda e: show_dashboard(page)),
            ],
            horizontal_alignment="center",
            alignment=ft.MainAxisAlignment.CENTER,
        )
    )
    page.update()


def show_dashboard(page: ft.Page):
    page.controls.clear()
    page.bgcolor = "white"
    page.title = "Panel Principal"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    rail = ft.NavigationRail(
        selected_index=0,
        label_type=ft.NavigationRailLabelType.ALL,
        min_width=90,
        min_extended_width=250,
        leading=ft.FloatingActionButton(icon=ft.Icons.CREATE, text="Add"),
        group_alignment=-0.9,
        destinations=[
            ft.NavigationRailDestination(
                icon=ft.Icons.FAVORITE_BORDER,
                selected_icon=ft.Icons.FAVORITE,
                label="First",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.BOOKMARK_BORDER,
                selected_icon=ft.Icons.BOOKMARK,
                label="Second",
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.SETTINGS_OUTLINED,
                selected_icon=ft.Icons.SETTINGS,
                label_content=ft.Text("Settings"),
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.CHAT_BUBBLE_OUTLINE,
                selected_icon=ft.Icons.CHAT,
                label_content=ft.Text("Chat"),
            ),
            ft.NavigationRailDestination(
                icon=ft.Icons.CHECKLIST_RTL_ROUNDED,
                selected_icon=ft.Icons.CHECK,
                label_content=ft.Text("Lista Scam"),
            ),
        ],
    )


    def crear_boton(texto, icono, ruta):
        return ft.Container(
            width=260,
            height=150,
            bgcolor="#E3E3E3",
            border_radius=12,
            alignment=ft.alignment.center,
            content=ft.Column(
                [
                    ft.Icon(icono, size=40, color="black"),
                    ft.Text(texto, size=18, color="black"),
                ],
                alignment="center",
                horizontal_alignment="center",
            ),
            on_click=lambda e: open_no_data_page(page, texto),
        )

    botones_grid = ft.Row(
        [
            ft.Column(
                [
                    crear_boton("Revisar registro de llamadas", ft.Icons.CALL, "llamadas"),
                    crear_boton("Blacklist", ft.Icons.BLOCK, "blacklist"),
                ],
                alignment="center",
                horizontal_alignment="center",
            ),
            ft.Column(
                [
                    crear_boton("Revisar correos", ft.Icons.EMAIL, "correos"),
                    crear_boton("Consejos para evitar estafas", ft.Icons.REPORT_GMAILERRORRED, "consejos"),
                ],
                alignment="center",
                horizontal_alignment="center",
            ),
        ],
        alignment="center",
        vertical_alignment="center",
        expand=True,
    )

    page.add(
        ft.Row(
            [
                rail,
                ft.VerticalDivider(width=1),
                ft.Container(
                    expand=True,
                    bgcolor="white",
                    alignment=ft.alignment.center,
                    content=botones_grid,
                ),
            ],
            expand=True,
        )
    )

    page.update()

def login_action(e):
    if email_field.value == VALID_EMAIL and password_field.value == VALID_PASSWORD:
        show_dashboard(e.page)
    else:
        e.page.snack_bar = ft.SnackBar(ft.Text("Credenciales incorrectas"))
        e.page.snack_bar.open = True
        e.page.update()


def reload_login(page: ft.Page):
    page.controls.clear()
    page.add(container)
    page.update()


container = ft.Container(
    content=ft.Column(
        [
            ft.Text("Iniciar sesión", size=30, text_align="CENTER", weight="w500"),
            ft.Checkbox(label="Recordar contraseña", check_color="Black"),
            email_field,
            password_field,
            ft.ElevatedButton(
                text="Iniciar",
                width=100,
                bgcolor="Black",
                color="white",
                on_click=login_action,
            ),
            ft.Text("Iniciar sesión con", text_align="center", width=150),
            ft.Row(
                [
                    ft.IconButton(icon=ft.Icons.EMAIL, tooltip="Google", icon_size=35),
                    ft.IconButton(icon=ft.Icons.FACEBOOK, tooltip="Facebook", icon_size=35),
                    ft.IconButton(icon=ft.Icons.APPLE, tooltip="Apple", icon_size=35),
                ]
            ),
            ft.Row(
                [
                    ft.Text("¿No tiene cuenta?"),
                    ft.TextButton("Crear cuenta"),
                ]
            ),
        ],
        horizontal_alignment="center",
        spacing=30,
    ),
    border_radius=10,
    width=400,
    height=600,
    padding=20,
    gradient=ft.LinearGradient(colors=[ft.Colors.RED, ft.Colors.BLUE, ft.Colors.BLUE]),
)

def main(page: ft.Page):
    page.vertical_alignment = "CENTER"
    page.horizontal_alignment = "CENTER"
    page.add(container)


ft.app(target=main)
