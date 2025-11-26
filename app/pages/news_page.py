import reflex as rx
from app.components.layout import layout
from app.states.news_state import NewsState
from app.states.auth_state import AuthState


def category_badge(category: str) -> rx.Component:
    return rx.el.span(
        category,
        class_name=rx.cond(
            category == "Alert",
            "bg-red-500/10 text-red-500 border-red-500/20",
            rx.cond(
                category == "Breach",
                "bg-orange-500/10 text-orange-500 border-orange-500/20",
                "bg-emerald-500/10 text-emerald-500 border-emerald-500/20",
            ),
        )
        + " text-xs font-semibold px-3 py-1 rounded-full border w-fit",
    )


def news_card(article: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                category_badge(article["category"]),
                rx.cond(
                    AuthState.is_admin,
                    rx.el.button(
                        rx.icon("trash-2", class_name="h-4 w-4"),
                        on_click=lambda: NewsState.delete_article(article["id"]),
                        class_name="text-red-500 hover:bg-red-500/10 p-1 rounded transition-colors",
                    ),
                ),
                class_name="flex justify-between items-start mb-3",
            ),
            rx.el.h3(
                article["title"],
                class_name="text-xl font-bold text-white mb-3 group-hover:text-emerald-400 transition-colors cursor-pointer",
                on_click=lambda: NewsState.select_article(article),
            ),
            rx.el.p(
                article["summary"],
                class_name="text-gray-400 text-sm mb-4 leading-relaxed line-clamp-3",
            ),
            rx.el.div(
                rx.el.span(article["published_at"], class_name="text-gray-600 text-xs"),
                rx.el.div(
                    rx.icon("clock", class_name="h-3 w-3 mr-1"),
                    rx.el.span("3 min", class_name="text-xs"),
                    class_name="flex items-center text-gray-600",
                ),
                class_name="flex justify-between items-center border-t border-slate-800 pt-4 mt-auto",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name="bg-slate-900 border border-slate-800 rounded-xl p-6 hover:border-emerald-500/50 hover:shadow-lg hover:shadow-emerald-900/20 transition-all duration-300 group h-full relative",
    )


def article_detail_modal() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.el.div(
                rx.el.div(
                    category_badge(NewsState.selected_article["category"]),
                    rx.el.span(
                        NewsState.selected_article["published_at"],
                        class_name="text-gray-500 text-sm",
                    ),
                    class_name="flex justify-between items-center mb-6",
                ),
                rx.dialog.title(
                    NewsState.selected_article["title"],
                    class_name="text-2xl font-bold text-white mb-6",
                ),
                rx.dialog.description(
                    rx.el.div(
                        NewsState.selected_article["content"],
                        class_name="text-gray-300 leading-relaxed whitespace-pre-wrap",
                    ),
                    class_name="mb-8",
                ),
                rx.el.div(
                    rx.el.button(
                        "Fermer",
                        on_click=NewsState.close_detail,
                        class_name="bg-slate-800 text-white px-4 py-2 rounded-lg hover:bg-slate-700 transition-colors",
                    ),
                    class_name="flex justify-end",
                ),
            ),
            class_name="bg-slate-900 border border-slate-700 p-8 rounded-2xl max-w-3xl w-full max-h-[85vh] overflow-y-auto",
        ),
        open=NewsState.is_detail_open,
        on_open_change=NewsState.close_detail,
    )


def add_article_modal() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(
                "Ajouter un article", class_name="text-xl font-bold text-white mb-4"
            ),
            rx.el.form(
                rx.el.div(
                    rx.el.label(
                        "Titre",
                        class_name="block text-sm font-medium text-gray-300 mb-1",
                    ),
                    rx.el.input(
                        name="title",
                        class_name="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-2 text-white focus:ring-emerald-500 focus:border-emerald-500",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Catégorie",
                        class_name="block text-sm font-medium text-gray-300 mb-1",
                    ),
                    rx.el.select(
                        rx.el.option("Prevention", value="Prevention"),
                        rx.el.option("Alert", value="Alert"),
                        rx.el.option("Breach", value="Breach"),
                        name="category",
                        class_name="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-2 text-white",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Résumé",
                        class_name="block text-sm font-medium text-gray-300 mb-1",
                    ),
                    rx.el.textarea(
                        name="summary",
                        rows=2,
                        class_name="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-2 text-white",
                    ),
                    class_name="mb-4",
                ),
                rx.el.div(
                    rx.el.label(
                        "Contenu complet",
                        class_name="block text-sm font-medium text-gray-300 mb-1",
                    ),
                    rx.el.textarea(
                        name="content",
                        rows=6,
                        class_name="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-2 text-white",
                    ),
                    class_name="mb-6",
                ),
                rx.el.div(
                    rx.el.button(
                        "Annuler",
                        type="button",
                        on_click=NewsState.close_editor,
                        class_name="text-gray-400 hover:text-white mr-4",
                    ),
                    rx.el.button(
                        "Publier",
                        type="submit",
                        class_name="bg-emerald-600 hover:bg-emerald-700 text-white px-6 py-2 rounded-lg font-medium",
                    ),
                    class_name="flex justify-end items-center",
                ),
                on_submit=NewsState.add_article,
            ),
            class_name="bg-slate-900 border border-slate-700 p-6 rounded-2xl max-w-2xl w-full",
        ),
        open=NewsState.is_editor_open,
        on_open_change=NewsState.close_editor,
    )


def category_filter_btn(name: str) -> rx.Component:
    return rx.el.button(
        name,
        on_click=lambda: NewsState.set_category(name),
        class_name=rx.cond(
            NewsState.selected_category == name,
            "bg-emerald-600 text-white border-emerald-500",
            "bg-slate-800 text-gray-400 border-slate-700 hover:border-emerald-500/50 hover:text-emerald-400",
        )
        + " px-4 py-2 rounded-full border text-sm font-medium transition-all",
    )


def news_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.h1(
                        "Dernières Actualités",
                        class_name="text-3xl md:text-5xl font-bold text-white mb-4",
                    ),
                    rx.el.p(
                        "Veille stratégique sur les cybermenaces, analyses d'incidents et guides de protection.",
                        class_name="text-lg text-gray-400 max-w-2xl",
                    ),
                    class_name="mb-8",
                ),
                rx.cond(
                    AuthState.is_admin,
                    rx.el.button(
                        rx.icon("plus", class_name="h-5 w-5 mr-2"),
                        "Nouvel Article",
                        on_click=NewsState.open_editor,
                        class_name="bg-emerald-600 hover:bg-emerald-700 text-white px-5 py-2.5 rounded-xl font-bold flex items-center shadow-lg shadow-emerald-900/20 transition-all",
                    ),
                ),
                class_name="flex flex-col md:flex-row justify-between items-start md:items-center mb-12 gap-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("search", class_name="text-gray-500 h-5 w-5 ml-3"),
                    rx.el.input(
                        placeholder="Rechercher...",
                        on_change=NewsState.set_search_query,
                        class_name="bg-transparent border-none text-white placeholder-gray-500 focus:ring-0 w-full ml-2",
                    ),
                    class_name="flex items-center bg-slate-800 border border-slate-700 rounded-xl w-full md:w-96 px-2 py-2 focus-within:border-emerald-500 transition-colors",
                ),
                rx.el.div(
                    category_filter_btn("Tous"),
                    category_filter_btn("Prevention"),
                    category_filter_btn("Alert"),
                    category_filter_btn("Breach"),
                    class_name="flex gap-2 overflow-x-auto pb-2 md:pb-0",
                ),
                class_name="flex flex-col md:flex-row gap-6 mb-12",
            ),
            rx.cond(
                NewsState.filtered_articles.length() > 0,
                rx.el.div(
                    rx.foreach(NewsState.filtered_articles, news_card),
                    class_name="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8",
                ),
                rx.el.div(
                    rx.icon("search-x", class_name="h-16 w-16 text-slate-700 mb-4"),
                    rx.el.h3(
                        "Aucun article trouvé",
                        class_name="text-xl font-bold text-white mb-2",
                    ),
                    rx.el.p(
                        "Essayez de modifier vos filtres de recherche.",
                        class_name="text-gray-500",
                    ),
                    class_name="flex flex-col items-center justify-center py-24 bg-slate-800/30 rounded-2xl border border-slate-800 border-dashed",
                ),
            ),
            article_detail_modal(),
            add_article_modal(),
            class_name="max-w-7xl mx-auto px-6 py-12 min-h-screen",
            on_mount=NewsState.load_articles,
        )
    )