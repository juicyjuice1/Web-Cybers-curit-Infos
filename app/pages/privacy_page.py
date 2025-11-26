import reflex as rx
from app.components.layout import layout


def privacy_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Politique de Confidentialité",
                    class_name="text-3xl font-bold text-white mb-8",
                ),
                rx.el.div(
                    rx.el.h2(
                        "1. Collecte des Données",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.p(
                        "Nous collectons uniquement les données nécessaires au fonctionnement du service. Cela inclut votre nom d'utilisateur, un hash sécurisé de votre mot de passe, et les informations de contact que vous choisissez de nous fournir.",
                        class_name="text-gray-400 mb-8 leading-relaxed",
                    ),
                    rx.el.h2(
                        "2. Chiffrement et Sécurité",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.p(
                        "La sécurité est notre priorité absolue. Toutes les données sensibles (emails, noms complets, messages) sont chiffrées en base de données utilisant l'algorithme AES-256. Les clés de chiffrement sont gérées de manière stricte et séparée des données.",
                        class_name="text-gray-400 mb-8 leading-relaxed",
                    ),
                    rx.el.h2(
                        "3. Vos Droits (RGPD)",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.ul(
                        rx.el.li("Droit d'accès à vos données chiffrées."),
                        rx.el.li("Droit de rectification."),
                        rx.el.li("Droit à l'oubli (suppression totale)."),
                        rx.el.li("Droit à la portabilité des données."),
                        class_name="list-disc list-inside text-gray-400 space-y-2 mb-8 ml-4",
                    ),
                    rx.el.h2(
                        "4. Cookies",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.p(
                        "Nous utilisons uniquement des cookies de session essentiels pour maintenir votre connexion sécurisée. Aucun cookie tiers de traçage publicitaire n'est utilisé.",
                        class_name="text-gray-400 mb-8 leading-relaxed",
                    ),
                    rx.el.h2(
                        "5. Base Légale du Traitement",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.p(
                        "Conformément à l'article 6 du RGPD, le traitement de vos données est fondé sur votre consentement explicite lors de l'inscription et notre intérêt légitime à sécuriser l'accès à nos services.",
                        class_name="text-gray-400 mb-8 leading-relaxed",
                    ),
                    rx.el.h2(
                        "6. Durée de Conservation",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.ul(
                        rx.el.li(
                            "Données de compte : Jusqu'à suppression du compte ou après 2 ans d'inactivité."
                        ),
                        rx.el.li("Logs de sécurité : 6 mois glissants."),
                        rx.el.li(
                            "Messages de contact : 1 an après clôture de la demande."
                        ),
                        class_name="list-disc list-inside text-gray-400 space-y-2 mb-8 ml-4",
                    ),
                    rx.el.h2(
                        "7. Transfert de Données",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.p(
                        "Toutes les données sont hébergées sur des serveurs sécurisés situés au sein de l'Union Européenne. Aucun transfert hors UE n'est effectué.",
                        class_name="text-gray-400 mb-8 leading-relaxed",
                    ),
                    rx.el.h2(
                        "8. Contact DPO",
                        class_name="text-xl font-bold text-emerald-400 mb-4",
                    ),
                    rx.el.p(
                        "Pour toute demande relative à vos données personnelles, vous pouvez contacter notre Délégué à la Protection des Données à : dpo@cybernews.local",
                        class_name="text-gray-400 mb-8 leading-relaxed",
                    ),
                    class_name="prose prose-invert max-w-none",
                ),
                class_name="max-w-4xl mx-auto px-6 py-16 bg-slate-800/30 rounded-2xl border border-slate-800",
            )
        )
    )