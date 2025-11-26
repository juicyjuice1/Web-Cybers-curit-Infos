import reflex as rx


def footer() -> rx.Component:
    return rx.el.footer(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h3(
                        "CyberNews", class_name="text-white font-bold text-lg mb-4"
                    ),
                    rx.el.p(
                        "Votre source de confiance pour la cybersécurité et la protection des données.",
                        class_name="text-gray-400 text-sm leading-relaxed",
                    ),
                    class_name="col-span-1 md:col-span-2",
                ),
                rx.el.div(
                    rx.el.h4(
                        "Liens Rapides", class_name="text-white font-semibold mb-4"
                    ),
                    rx.el.div(
                        rx.el.a(
                            "Actualités",
                            href="/",
                            class_name="text-gray-400 hover:text-emerald-400 text-sm block mb-2",
                        ),
                        rx.el.a(
                            "Recommandations",
                            href="/recommendations",
                            class_name="text-gray-400 hover:text-emerald-400 text-sm block mb-2",
                        ),
                        rx.el.a(
                            "Contact",
                            href="/contact",
                            class_name="text-gray-400 hover:text-emerald-400 text-sm block mb-2",
                        ),
                        class_name="flex flex-col",
                    ),
                ),
                rx.el.div(
                    rx.el.h4("Légal", class_name="text-white font-semibold mb-4"),
                    rx.el.div(
                        rx.el.a(
                            "Confidentialité",
                            href="/privacy",
                            class_name="text-gray-400 hover:text-emerald-400 text-sm block mb-2",
                        ),
                        rx.el.a(
                            "Conditions",
                            href="#",
                            class_name="text-gray-400 hover:text-emerald-400 text-sm block mb-2",
                        ),
                        class_name="flex flex-col",
                    ),
                ),
                class_name="grid grid-cols-1 md:grid-cols-4 gap-8 max-w-7xl mx-auto px-6 py-12",
            ),
            rx.el.div(
                rx.el.p(
                    "© 2024 CyberNews. Données sécurisées par AES-256.",
                    class_name="text-center text-gray-600 text-sm",
                ),
                class_name="border-t border-slate-800 py-6",
            ),
            class_name="bg-slate-950 border-t border-slate-800",
        )
    )