import flet as ft
from app.styles.estilos import Buttons, Card, Colors, Inputs, Textos

def home_view(page: ft.Page):
    # Title
    titulo = ft.Text("APLICACIÓN DE PRODUCTOS", style=Textos.H1)
    subtitulo = ft.Text("Ingrese los datos del producto", style=Textos.H2)
    
    # Input fields
    nombre_producto = ft.TextField(label="NOMBRE DEL PRODUCTO", **Inputs.INPUT_PRIMARY)
    precio = ft.TextField(label="PRECIO", **Inputs.INPUT_PRIMARY)
    cantidad = ft.TextField(label="CANTIDAD", **Inputs.INPUT_PRIMARY)
    
    # Display fields for results
    resultado_producto = ft.Text("Producto: -", style=Textos.text)
    resultado_precio = ft.Text("Precio: -", style=Textos.text)
    resultado_cantidad = ft.Text("Cantidad: -", style=Textos.text)
    resultado_total = ft.Text("Total: $0.00", style=Textos.H2)
    
    async def calcular_total(e):
        # Get values
        nombre = nombre_producto.value
        precio_val = precio.value
        cantidad_val = cantidad.value
        
        # Validate inputs
        if not nombre or not precio_val or not cantidad_val:
            page.show_snack_bar(ft.SnackBar(content=ft.Text("Por favor complete todos los campos")))
            page.update()
            return
        
        try:
            precio_float = float(precio_val)
            cantidad_int = int(cantidad_val)
            total = precio_float * cantidad_int
            
            # Update results
            resultado_producto.value = f"Producto: {nombre}"
            resultado_precio.value = f"Precio: ${precio_float:.2f}"
            resultado_cantidad.value = f"Cantidad: {cantidad_int}"
            resultado_total.value = f"Total: ${total:.2f}"
            
            page.update()
            
        except ValueError:
            page.show_snack_bar(ft.SnackBar(content=ft.Text("Precio y cantidad deben ser números")))
            page.update()
    
    # Calculate button
    btn_calcular = ft.ElevatedButton(
        "Calcular Total",
        style=Buttons.BUTTON_PRIMARY,
        on_click=calcular_total
    )
    
    # Results container
    resultados = ft.Container(
        content=ft.Column(
            controls=[
                resultado_producto,
                resultado_precio,
                resultado_cantidad,
                ft.Divider(),
                resultado_total
            ],
            spacing=10
        ),
        padding=20,
        bgcolor=Colors.CARD,
        border_radius=12,
        margin=ft.margin.only(top=20)
    )
    
    # Main column
    columna = ft.Column(
        controls=[titulo, subtitulo, nombre_producto, precio, cantidad, btn_calcular, resultados],
        spacing=16,
        alignment=ft.MainAxisAlignment.CENTER
    )
    
    # Card container
    card = ft.Container(content=columna, **Card.tarjeta)
    
    return ft.Container(
        padding=10,
        alignment=ft.alignment.Alignment(0, 0),
        content=card
    )
