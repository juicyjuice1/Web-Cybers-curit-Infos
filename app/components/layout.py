import reflex as rx
from app.components.navbar import navbar
from app.components.footer import footer


def layout(child: rx.Component) -> rx.Component:
    return rx.el.div(
        navbar(),
        rx.el.main(
            child,
            class_name="flex-grow bg-slate-900 min-h-screen text-gray-100 font-['Inter'] selection:bg-emerald-500/30",
        ),
        footer(),
        class_name="flex flex-col min-h-screen font-['Inter'] bg-slate-900",
    )