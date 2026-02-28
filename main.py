import flet as ft
##
##
from app.views.home import home_view
def main(page:ft.Page):
    page.title="APLICACION CON ESTILOS"
    page.scroll=ft.ScrollMode.ADAPTIVE
    page.add(home_view(page))
if __name__ =="__main__":
    ft.run(main)