import reflex as rx
from app.states.auth_state import AuthState


def navbar_link(text: str, url: str) -> rx.Component:
    return rx.el.a(
        text,
        href=url,
        class_name="text-gray-300 hover:text-emerald-400 transition-colors font-medium text-sm tracking-wide",
    )


def navbar() -> rx.Component:
    return rx.el.nav(
        rx.el.div(
            rx.el.div(
                rx.el.a(
                    rx.el.div(
                        rx.icon("shield-check", class_name="h-8 w-8 text-emerald-500"),
                        rx.el.span(
                            "CYBER",
                            class_name="text-white font-bold text-xl tracking-tighter",
                        ),
                        rx.el.span(
                            "NEWS",
                            class_name="text-emerald-500 font-bold text-xl tracking-tighter",
                        ),
                        class_name="flex items-center gap-2",
                    ),
                    href="/",
                ),
                rx.el.div(
                    navbar_link("Actualités", "/"),
                    navbar_link("Recommandations", "/recommendations"),
                    navbar_link("Fichiers", "/files"),
                    navbar_link("Confidentialité", "/privacy"),
                    navbar_link("Contact", "/contact"),
                    class_name="hidden md:flex items-center gap-8",
                ),
                rx.el.div(
                    rx.cond(
                        AuthState.is_authenticated,
                        rx.el.div(
                            rx.el.span(
                                rx.icon("user", class_name="h-4 w-4"),
                                AuthState.current_username,
                                class_name="text-gray-300 text-sm flex items-center gap-2 mr-4",
                            ),
                            rx.el.button(
                                "Déconnexion",
                                on_click=AuthState.logout,
                                class_name="text-sm bg-gray-800 text-red-400 border border-red-900/50 px-4 py-2 rounded-lg hover:bg-red-900/20 transition-all",
                            ),
                            class_name="flex items-center",
                        ),
                        rx.el.a(
                            rx.el.button(
                                "Connexion / Inscription",
                                class_name="text-sm bg-emerald-600 text-white px-5 py-2 rounded-lg hover:bg-emerald-700 transition-all shadow-lg shadow-emerald-900/20 font-medium",
                            ),
                            href="/signup",
                        ),
                    ),
                    class_name="hidden md:flex items-center",
                ),
                class_name="flex items-center justify-between h-20 max-w-7xl mx-auto px-6",
            ),
            class_name="bg-slate-900 border-b border-slate-800 sticky top-0 z-50 backdrop-blur-lg bg-opacity-90",
        )
    )