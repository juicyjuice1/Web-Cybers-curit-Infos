import reflex as rx
from app.components.layout import layout
from app.states.auth_state import AuthState


def signup_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    on_mount=AuthState.ensure_csrf, class_name="w-full max-w-md mx-auto"
                ),
                rx.el.div(
                    rx.el.h1(
                        "Espace Membre",
                        class_name="text-2xl font-bold text-white mb-2 text-center",
                    ),
                    rx.el.p(
                        "Accédez à des ressources exclusives.",
                        class_name="text-gray-400 text-sm mb-8 text-center",
                    ),
                    rx.cond(
                        AuthState.auth_error,
                        rx.el.div(
                            rx.icon("badge_alert", class_name="h-4 w-4 text-red-500"),
                            rx.el.span(
                                AuthState.auth_error,
                                class_name="text-red-500 text-sm font-medium",
                            ),
                            class_name="bg-red-500/10 border border-red-500/20 p-3 rounded-lg mb-6 flex items-center gap-2",
                        ),
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.label(
                                "Nom d'utilisateur",
                                class_name="block text-sm font-medium text-gray-300 mb-1",
                            ),
                            rx.el.input(
                                type="text",
                                name="username",
                                placeholder="cyberuser",
                                on_change=AuthState.set_username.debounce(500),
                                class_name="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                                default_value=AuthState.username,
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Email (Chiffré)",
                                class_name="block text-sm font-medium text-gray-300 mb-1",
                            ),
                            rx.el.input(
                                type="email",
                                name="email",
                                placeholder="user@secure.com",
                                on_change=AuthState.set_email.debounce(500),
                                class_name="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                                default_value=AuthState.email,
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Nom Complet (Chiffré)",
                                class_name="block text-sm font-medium text-gray-300 mb-1",
                            ),
                            rx.el.input(
                                type="text",
                                name="full_name",
                                placeholder="John Doe",
                                on_change=AuthState.set_full_name.debounce(500),
                                class_name="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                                default_value=AuthState.full_name,
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Mot de passe",
                                class_name="block text-sm font-medium text-gray-300 mb-1",
                            ),
                            rx.el.input(
                                type="password",
                                name="password",
                                on_change=AuthState.update_password_strength.debounce(
                                    500
                                ),
                                class_name="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                                default_value=AuthState.password,
                            ),
                            rx.cond(
                                AuthState.password != "",
                                rx.el.div(
                                    rx.el.div(
                                        rx.el.div(
                                            class_name=f"h-1.5 rounded-full transition-all duration-300 {AuthState.password_strength_color}",
                                            style={
                                                "width": f"{(AuthState.password_score + 1) * 20}%"
                                            },
                                        ),
                                        class_name="w-full bg-gray-700 rounded-full h-1.5 mt-2 mb-1",
                                    ),
                                    rx.el.div(
                                        rx.el.span(
                                            "Force : ", class_name="text-gray-500"
                                        ),
                                        rx.el.span(
                                            AuthState.password_strength_label,
                                            class_name=f"font-medium {AuthState.password_strength_color.replace('bg-', 'text-')}",
                                        ),
                                        class_name="text-xs flex justify-between",
                                    ),
                                    rx.el.p(
                                        "Requis : 12+ chars, Majuscule, Minuscule, Chiffre, Symbole",
                                        class_name="text-[10px] text-gray-500 mt-1",
                                    ),
                                ),
                            ),
                            class_name="mb-4",
                        ),
                        rx.el.div(
                            rx.el.label(
                                "Confirmer le mot de passe",
                                class_name="block text-sm font-medium text-gray-300 mb-1",
                            ),
                            rx.el.input(
                                type="password",
                                name="confirm_password",
                                on_change=AuthState.set_confirm_password.debounce(500),
                                class_name="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none transition-all",
                                default_value=AuthState.confirm_password,
                            ),
                            class_name="mb-8",
                        ),
                        rx.el.button(
                            "S'inscrire de manière sécurisée",
                            on_click=AuthState.register,
                            class_name="w-full bg-emerald-600 hover:bg-emerald-700 text-white font-medium py-2.5 rounded-lg transition-colors shadow-lg shadow-emerald-900/20",
                        ),
                    ),
                    rx.el.div(
                        rx.el.div(class_name="h-px bg-slate-700 w-full"),
                        rx.el.span(
                            "OU SE CONNECTER",
                            class_name="text-xs text-gray-500 whitespace-nowrap px-2 uppercase",
                        ),
                        rx.el.div(class_name="h-px bg-slate-700 w-full"),
                        class_name="flex items-center my-6",
                    ),
                    rx.el.form(
                        rx.el.div(
                            rx.el.input(
                                type="text",
                                name="username",
                                placeholder="Nom d'utilisateur",
                                class_name="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white mb-3 focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none",
                            ),
                            rx.el.input(
                                type="password",
                                name="password",
                                placeholder="Mot de passe",
                                class_name="w-full bg-slate-900 border border-slate-700 rounded-lg px-4 py-2 text-white mb-4 focus:border-emerald-500 focus:ring-1 focus:ring-emerald-500 outline-none",
                            ),
                            rx.el.button(
                                "Connexion",
                                type="submit",
                                class_name="w-full bg-slate-800 hover:bg-slate-700 text-white font-medium py-2.5 rounded-lg transition-colors border border-slate-700",
                            ),
                        ),
                        on_submit=AuthState.login,
                    ),
                    class_name="bg-slate-800 p-8 rounded-2xl border border-slate-700 shadow-2xl max-w-md w-full mx-auto",
                ),
                class_name="flex items-center justify-center min-h-[80vh] px-4",
            )
        )
    )