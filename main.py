from db import main_db
import flet as ft


def main(page: ft.Page):
    page.title = "Список покупок"
    page.theme_mode = ft.ThemeMode.LIGHT

    product_list = ft.Column()
    filter_type = 'all'

    counter_label = ft.Text(value="Куплено 0", size=16)

    def load_list():
        product_list.controls.clear()
        bought_count = 0
        for list_id, list_text, quantity, bought in main_db.get_list(filter_type):
            product_list.controls.append(create_list_row(list_id, list_text, quantity, bought))
            if bought:
                bought_count += 1

        counter_label.value = f"Куплено {bought_count} из {len(product_list.controls)}"
        page.update()

    def create_list_row(list_id, list_text, quantity, bought):
        name_field = ft.TextField(value=list_text, read_only=True, expand=True)
        qty_field = ft.TextField(value=str(quantity), read_only=True, width=60)

        checkbox = ft.Checkbox(
            value=bool(bought),
            on_change=lambda e: toggle_list(list_id, e.control.value)
        )

        def delete_list(_):
            main_db.delete_list(list_id)
            load_list()

        delete_button = ft.IconButton(icon=ft.Icons.DELETE, on_click=delete_list)
        return ft.Row([checkbox, name_field, qty_field, delete_button])

    def add_list(_):
        if list_input.value and qty_input.value.isdigit():
            item_name = list_input.value
            quantity = int(qty_input.value)
            list_id = main_db.add_list(item_name, quantity)
            product_list.controls.append(create_list_row(list_id, item_name, quantity, False))
            list_input.value = ""
            qty_input.value = "1"
            load_list()

    def set_filter(filter_value):
        nonlocal filter_type
        filter_type = filter_value
        load_list()

    def toggle_list(list_id, is_bough):
        main_db.update_list(list_id, int(is_bough))
        load_list()

    list_input = ft.TextField(label='Товар', expand=True)
    qty_input = ft.TextField(label='Кол-во', width=60, value="1")
    add_button = ft.ElevatedButton("Добавить", on_click=add_list)

    filter_buttons = ft.Row([
        ft.ElevatedButton('Все', on_click=lambda e: set_filter('all')),
        ft.ElevatedButton('Некупленные', on_click=lambda e: set_filter('nonbought')),
        ft.ElevatedButton('Купленные', on_click=lambda e: set_filter('bought'))
    ], alignment=ft.MainAxisAlignment.SPACE_EVENLY)

    page.add(
        ft.Row([list_input, qty_input, add_button]),
        filter_buttons,
        counter_label,
        product_list
    )

    load_list()


if __name__ == "__main__":
    main_db.init_db()
    ft.app(target=main)
