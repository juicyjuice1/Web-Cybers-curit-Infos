import reflex as rx
from app.components.layout import layout
from app.states.recommendations_state import RecommendationsState


def checklist_item(label: str, key: str) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            rx.el.input(
                type="checkbox",
                on_change=lambda _: RecommendationsState.toggle_check(key),
                checked=RecommendationsState.checklist[key],
                class_name="w-5 h-5 text-emerald-600 rounded border-gray-300 focus:ring-emerald-500",
            ),
            rx.el.span(label, class_name="ml-3 text-gray-300"),
            class_name="flex items-center p-3 bg-slate-800 rounded-lg border border-slate-700 hover:border-emerald-500/50 transition-all cursor-pointer select-none",
        )
    )


def content_card(
    title: str, content: str, icon: str, color: str = "text-emerald-400"
) -> rx.Component:
    return rx.el.div(
        rx.icon(icon, class_name=f"h-10 w-10 {color} mb-4"),
        rx.el.h3(title, class_name="text-xl font-bold text-white mb-3"),
        rx.el.p(content, class_name="text-gray-400 leading-relaxed text-sm"),
        class_name="bg-slate-900 p-6 rounded-xl border border-slate-800 hover:border-slate-600 transition-all",
    )


def guide_download(title: str, filename: str) -> rx.Component:
    return rx.el.a(
        rx.el.div(
            rx.icon("file-text", class_name="h-6 w-6 text-red-400 mr-3"),
            rx.el.div(
                rx.el.h4(title, class_name="text-white font-semibold"),
                rx.el.p("PDF • 2.4 MB", class_name="text-xs text-gray-500"),
            ),
            rx.icon(
                "download",
                class_name="h-5 w-5 text-gray-500 ml-auto group-hover:text-emerald-400 transition-colors",
            ),
            class_name="flex items-center",
        ),
        href="#",
        class_name="block bg-slate-800 p-4 rounded-xl border border-slate-700 hover:bg-slate-750 group transition-all mb-3",
    )


def recommendations_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Centre de Recommandations",
                    class_name="text-3xl md:text-5xl font-bold text-white mb-6",
                ),
                rx.el.p(
                    "Guides pratiques, checklists interactives et ressources pour sécuriser votre environnement numérique.",
                    class_name="text-xl text-gray-400 max-w-3xl mb-12",
                ),
                class_name="text-center py-12",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.h2(
                        "Évaluez votre niveau de sécurité",
                        class_name="text-2xl font-bold text-white mb-6",
                    ),
                    rx.el.div(
                        rx.el.div(
                            checklist_item(
                                "J'utilise un gestionnaire de mots de passe (Bitwarden, Dashlane...)",
                                "pwd_mgr",
                            ),
                            checklist_item(
                                "Le MFA est activé sur mes comptes critiques (Email, Banque)",
                                "mfa",
                            ),
                            checklist_item(
                                "Mes sauvegardes sont automatisées (Règle 3-2-1)",
                                "backup",
                            ),
                            checklist_item(
                                "Je sais identifier un email de phishing (URL, expéditeur)",
                                "phishing",
                            ),
                            checklist_item(
                                "Mes logiciels et OS sont à jour", "updates"
                            ),
                            checklist_item(
                                "J'utilise un antivirus à jour", "antivirus"
                            ),
                            class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mb-8",
                        ),
                        rx.el.div(
                            rx.el.div(
                                rx.el.span(
                                    "Votre Score: ",
                                    class_name="text-gray-400 font-medium",
                                ),
                                rx.el.span(
                                    rx.cond(
                                        RecommendationsState.score > 0,
                                        f"{RecommendationsState.score}%",
                                        "0%",
                                    ),
                                    class_name="text-4xl font-bold text-white ml-2",
                                ),
                                class_name="flex items-baseline mb-2",
                            ),
                            rx.el.div(
                                rx.el.div(
                                    class_name=f"h-full rounded-full transition-all duration-500 {RecommendationsState.level_color.replace('text', 'bg')}",
                                    style={"width": f"{RecommendationsState.score}%"},
                                ),
                                class_name="h-4 w-full bg-slate-700 rounded-full overflow-hidden mb-2",
                            ),
                            rx.el.p(
                                rx.el.span("Niveau : "),
                                rx.el.span(
                                    RecommendationsState.level,
                                    class_name=f"font-bold {RecommendationsState.level_color}",
                                ),
                                class_name="text-sm text-gray-400",
                            ),
                            class_name="bg-slate-900/50 p-6 rounded-xl border border-slate-800",
                        ),
                    ),
                    class_name="bg-slate-800 p-8 rounded-2xl border border-slate-700 mb-20 shadow-2xl",
                ),
                class_name="max-w-4xl mx-auto",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.button(
                        "Particuliers",
                        on_click=lambda: RecommendationsState.set_tab("individuals"),
                        class_name=rx.cond(
                            RecommendationsState.selected_tab == "individuals",
                            "text-emerald-400 border-b-2 border-emerald-400 bg-slate-800/50",
                            "text-gray-400 hover:text-white",
                        )
                        + " flex-1 py-4 font-medium transition-all text-lg",
                    ),
                    rx.el.button(
                        "Entreprises",
                        on_click=lambda: RecommendationsState.set_tab("enterprise"),
                        class_name=rx.cond(
                            RecommendationsState.selected_tab == "enterprise",
                            "text-blue-400 border-b-2 border-blue-400 bg-slate-800/50",
                            "text-gray-400 hover:text-white",
                        )
                        + " flex-1 py-4 font-medium transition-all text-lg",
                    ),
                    class_name="flex border-b border-slate-700 mb-12",
                ),
                rx.cond(
                    RecommendationsState.selected_tab == "individuals",
                    rx.el.div(
                        rx.el.h3(
                            "Protection Personnelle Essentielle",
                            class_name="text-2xl font-bold text-white mb-8",
                        ),
                        rx.el.div(
                            content_card(
                                "Gestion des Mots de Passe",
                                "Arrêtez de réutiliser vos mots de passe. Utilisez un gestionnaire (Bitwarden, 1Password) pour générer et stocker des phrases secrètes uniques pour chaque service.",
                                "key",
                            ),
                            content_card(
                                "Authentification Multi-Facteurs (MFA)",
                                "Le mot de passe ne suffit plus. Activez le MFA (TOTP ou YubiKey) sur vos emails, réseaux sociaux et comptes bancaires. Évitez le SMS si possible.",
                                "shield-check",
                            ),
                            content_card(
                                "Détection du Phishing",
                                "Méfiez-vous de l'urgence. Vérifiez toujours l'URL avant de cliquer. Aucune banque ne vous demandera vos codes par email ou SMS.",
                                "mail-warning",
                            ),
                            content_card(
                                "Sauvegardes Automatiques",
                                "Les ransomwares peuvent tout chiffrer. Utilisez un disque dur externe déconnecté après usage ou un cloud sécurisé pour vos photos et documents.",
                                "save",
                            ),
                            class_name="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12",
                        ),
                        rx.el.div(
                            rx.el.h3(
                                "Ressources Téléchargeables",
                                class_name="text-xl font-bold text-white mb-6",
                            ),
                            rx.el.div(
                                guide_download(
                                    "Guide Complet : Sécuriser sa vie numérique",
                                    "guide_perso.pdf",
                                ),
                                guide_download(
                                    "Checklist : Hygiène numérique quotidienne",
                                    "checklist_perso.pdf",
                                ),
                                class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                            ),
                        ),
                    ),
                ),
                rx.cond(
                    RecommendationsState.selected_tab == "enterprise",
                    rx.el.div(
                        rx.el.h3(
                            "Stratégie de Défense en Profondeur",
                            class_name="text-2xl font-bold text-white mb-8",
                        ),
                        rx.el.div(
                            content_card(
                                "Politique de Sauvegarde 3-2-1",
                                "3 copies de données, sur 2 supports différents, dont 1 hors site (immutable si possible). Testez la restauration tous les trimestres.",
                                "database-backup",
                                "text-blue-400",
                            ),
                            content_card(
                                "Sensibilisation des Employés",
                                "L'humain est le maillon fort. Organisez des campagnes de faux phishing et des formations régulières sur les risques (CEO Fraud, Ransomware).",
                                "users",
                                "text-blue-400",
                            ),
                            content_card(
                                "Segmentation Réseau",
                                "Empêchez la propagation latérale des attaques. Isolez les systèmes critiques, le Wi-Fi invité et les postes de travail standards.",
                                "network",
                                "text-blue-400",
                            ),
                            content_card(
                                "Gestion des Vulnérabilités",
                                "Scannez régulièrement votre infrastructure. Appliquez les correctifs critiques sous 48h. Remplacez les systèmes obsolètes (EOL).",
                                "siren",
                                "text-blue-400",
                            ),
                            class_name="grid grid-cols-1 md:grid-cols-2 gap-8 mb-12",
                        ),
                        rx.el.div(
                            rx.el.h3(
                                "Documents pour DSI & RSSI",
                                class_name="text-xl font-bold text-white mb-6",
                            ),
                            rx.el.div(
                                guide_download(
                                    "Modèle de PSSI (Politique de Sécurité)",
                                    "modele_pssi.pdf",
                                ),
                                guide_download(
                                    "Plan de Réponse à Incident (Ransomware)",
                                    "plan_crise.pdf",
                                ),
                                class_name="grid grid-cols-1 md:grid-cols-2 gap-6",
                            ),
                        ),
                    ),
                ),
                class_name="max-w-5xl mx-auto",
            ),
            class_name="max-w-7xl mx-auto px-6 pb-24",
        )
    )