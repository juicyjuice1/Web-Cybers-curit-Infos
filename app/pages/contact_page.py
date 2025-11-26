import reflex as rx
from app.components.layout import layout
from app.states.contact_state import ContactState


def contact_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.div(on_mount=ContactState.ensure_csrf, class_name="w-full"),
                rx.el.div(
                    rx.el.h1(
                        "Contact Sécurisé",
                        class_name="text-3xl font-bold text-white mb-4",
                    ),
                    rx.el.p(
                        "Vos messages sont chiffrés avec AES-256 avant d'être stockés dans notre base de données.",
                        class_name="text-gray-400 mb-8",
                    ),
                    rx.cond(
                        ContactState.submit_status,
                        rx.el.div(
                            rx.el.p(
                                ContactState.submit_status,
                                class_name=rx.cond(
                                    ContactState.is_success,
                                    "text-emerald-400",
                                    "text-red-400",
                                ),
                            ),
                            class_name="mb-6 p-4 rounded-lg bg-slate-800 border border-slate-700",
                        ),
                    ),
                    rx.el.form(
                        rx.el.input(
                            name="_honey",
                            type="text",
                            class_name="opacity-0 absolute -z-10 h-0 w-0",
                            tab_index=-1,
                            auto_complete="off",
                        ),
                        rx.el.input(
                            type="hidden",
                            name="csrf_token",
                            value=ContactState.csrf_token,
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Votre Nom",
                                class_name="block text-sm font-medium text-gray-300 mb-2",
                            ),
                            rx.el.input(
                                name="name",
                                class_name="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-3 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Email",
                                class_name="block text-sm font-medium text-gray-300 mb-2",
                            ),
                            rx.el.input(
                                type="email",
                                name="email",
                                class_name="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-3 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                            ),
                            class_name="mb-6",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Message (Chiffré)",
                                class_name="block text-sm font-medium text-gray-300 mb-2",
                            ),
                            rx.el.textarea(
                                name="message",
                                rows=5,
                                class_name="w-full bg-slate-800 border border-slate-700 rounded-xl px-4 py-3 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                            ),
                            class_name="mb-8",
                        ),
                        rx.el.button(
                            rx.icon("lock", class_name="h-4 w-4 mr-2"),
                            "Envoyer le message chiffré",
                            type="submit",
                            class_name="inline-flex items-center justify-center bg-emerald-600 hover:bg-emerald-700 text-white font-bold py-3 px-8 rounded-xl transition-colors shadow-lg shadow-emerald-900/20",
                        ),
                        on_submit=ContactState.submit_contact,
                        reset_on_submit=True,
                    ),
                    class_name="max-w-2xl mx-auto",
                ),
                class_name="max-w-7xl mx-auto px-6 py-16",
            )
        )
    )