import reflex as rx
from app.models import NewsArticle
from sqlmodel import select
from datetime import datetime


class NewsState(rx.State):
    articles: list[dict] = []
    search_query: str = ""
    selected_category: str = "Tous"
    selected_article: dict = {}
    is_detail_open: bool = False
    is_editor_open: bool = False
    page: int = 1
    limit: int = 9

    @rx.event
    async def load_articles(self):
        """Load articles from DB, seeding if empty. Falls back to mock data on error."""
        try:
            with rx.session() as session:
                results = session.exec(
                    select(NewsArticle).order_by(NewsArticle.published_at.desc())
                ).all()
                if not results:
                    seed_articles = [
                        NewsArticle(
                            title="Augmentation massive des attaques Ransomware en 2024",
                            content="""
                            Une nouvelle étude montre une hausse de 45% des attaques par ransomware ciblant les infrastructures critiques.

                            Les groupes cybercriminels adoptent désormais des tactiques de "triple extorsion" : 
                            1. Chiffrement des données
                            2. Menace de publication (exfiltration)
                            3. Harcèlement des clients/partenaires de la victime

                            Il est impératif de vérifier vos sauvegardes (règle 3-2-1) et de segmenter votre réseau pour limiter la propagation.
                            """,
                            summary="Les ransomwares continuent de menacer les entreprises mondiales avec des tactiques d'extorsion double et triple.",
                            category="Alert",
                            author="CyberWatch Team",
                            published_at=datetime.now(),
                        ),
                        NewsArticle(
                            title="Vulnérabilité critique Zero-Day dans les routeurs populaires",
                            content="""
                            Les experts en sécurité ont identifié une faille critique (CVSS 9.8) permettant l'exécution de code à distance sans authentification sur plusieurs modèles de routeurs grand public.

                            Les fabricants concernés ont publié des correctifs d'urgence. Si vous utilisez des équipements réseau standards, connectez-vous à votre interface d'administration et vérifiez les mises à jour immédiatement.
                            """,
                            summary="Mettez à jour vos firmwares immédiatement pour éviter toute intrusion réseau via cette faille CVSS 9.8.",
                            category="Breach",
                            author="SecuLab",
                            published_at=datetime.now(),
                        ),
                        NewsArticle(
                            title="L'importance du MFA pour la protection des données",
                            content="""
                            L'authentification multifacteur (MFA) reste le rempart le plus efficace contre le vol de compte. Selon Microsoft, le MFA bloque 99.9% des attaques automatisées sur les comptes.

                            Privilégiez les applications d'authentification (Google/Microsoft Authenticator) ou les clés de sécurité (YubiKey) plutôt que les SMS, qui sont vulnérables aux attaques par SIM Swapping.
                            """,
                            summary="Guide complet sur pourquoi et comment activer le MFA partout. Abandonnez le SMS pour des méthodes plus robustes.",
                            category="Prevention",
                            author="Admin",
                            published_at=datetime.now(),
                        ),
                        NewsArticle(
                            title="Phishing IA : La nouvelle frontière de l'ingénierie sociale",
                            content="""
                            L'utilisation de l'IA générative permet aux attaquants de créer des emails de phishing sans fautes d'orthographe, contextuellement pertinents et très convaincants.

                            Soyez vigilants face aux demandes urgentes, même si elles semblent provenir de votre hiérarchie. Vérifiez toujours via un canal secondaire.
                            """,
                            summary="L'IA rend les emails de phishing plus difficiles à détecter. Apprenez à repérer les signaux faibles.",
                            category="Alert",
                            author="CyberAnalyst",
                            published_at=datetime.now(),
                        ),
                    ]
                    for article in seed_articles:
                        session.add(article)
                    session.commit()
                    results = session.exec(
                        select(NewsArticle).order_by(NewsArticle.published_at.desc())
                    ).all()
                self.articles = [
                    {
                        "id": article.id,
                        "title": article.title,
                        "content": article.content,
                        "summary": article.summary,
                        "category": article.category,
                        "image_url": article.image_url,
                        "author": article.author,
                        "published_at": article.published_at.strftime("%Y-%m-%d %H:%M")
                        if article.published_at
                        else "",
                    }
                    for article in results
                ]
        except Exception as e:
            import logging

            logging.exception(f"Database error in load_articles: {e}")
            self.articles = [
                {
                    "id": 1,
                    "title": "Mode Secours : Base de données inaccessible",
                    "content": "Le système fonctionne en mode dégradé.",
                    "summary": "Impossible de charger les actualités depuis la base de données. Affichage des données de secours.",
                    "category": "Alert",
                    "author": "System",
                    "published_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
                }
            ]

    @rx.event
    async def add_article(self, form_data: dict):
        """Add a new article (Admin only) with Audit Log."""
        from app.states.auth_state import AuthState
        from app.models import AuditLog

        auth = await self.get_state(AuthState)
        if not auth.is_admin:
            return rx.toast.error("Action non autorisée.")
        try:
            with rx.session() as session:
                new_article = NewsArticle(
                    title=form_data["title"],
                    content=form_data["content"],
                    summary=form_data["summary"],
                    category=form_data["category"],
                    author=auth.current_username,
                    published_at=datetime.now(),
                )
                session.add(new_article)
                log = AuditLog(
                    username=auth.current_username,
                    action="CREATE_ARTICLE",
                    details=f"Title: {form_data['title']}",
                    timestamp=datetime.now(),
                )
                session.add(log)
                session.commit()
            self.is_editor_open = False
            return [
                NewsState.load_articles,
                rx.toast.success("Article publié avec succès."),
            ]
        except Exception as e:
            import logging

            logging.exception(f"Error adding article: {e}")
            return rx.toast.error("Erreur lors de la publication.")

    @rx.event
    async def delete_article(self, article_id: int):
        """Delete an article (Admin only) with Audit Log."""
        from app.states.auth_state import AuthState
        from app.models import AuditLog

        auth = await self.get_state(AuthState)
        if not auth.is_admin:
            return rx.toast.error("Action non autorisée.")
        try:
            with rx.session() as session:
                article = session.exec(
                    select(NewsArticle).where(NewsArticle.id == article_id)
                ).first()
                if article:
                    log = AuditLog(
                        username=auth.current_username,
                        action="DELETE_ARTICLE",
                        details=f"ID: {article_id}, Title: {article.title}",
                        timestamp=datetime.now(),
                    )
                    session.add(log)
                    session.delete(article)
                    session.commit()
            return [NewsState.load_articles, rx.toast.info("Article supprimé.")]
        except Exception as e:
            import logging

            logging.exception(f"Error deleting article: {e}")
            return rx.toast.error("Erreur lors de la suppression.")

    @rx.event
    def select_article(self, article: dict):
        """Open article details modal."""
        self.selected_article = article
        self.is_detail_open = True

    @rx.event
    def close_detail(self):
        self.is_detail_open = False

    @rx.event
    def open_editor(self):
        self.is_editor_open = True

    @rx.event
    def close_editor(self):
        self.is_editor_open = False

    @rx.event
    def set_category(self, category: str):
        self.selected_category = category

    @rx.var
    def filtered_articles(self) -> list[dict]:
        filtered = self.articles
        if self.search_query:
            q = self.search_query.lower()
            filtered = [
                a
                for a in filtered
                if q in a["title"].lower() or q in a["summary"].lower()
            ]
        if self.selected_category != "Tous":
            filtered = [a for a in filtered if a["category"] == self.selected_category]
        return filtered