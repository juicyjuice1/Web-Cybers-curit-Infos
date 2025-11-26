import reflex as rx
from app.components.layout import layout
from app.states.file_state import FileState
from app.states.auth_state import AuthState


def file_card(file: dict) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("file-text", class_name="h-8 w-8 text-emerald-500 mb-3"),
            rx.el.div(
                rx.el.h4(
                    file["original_filename"],
                    class_name="text-white font-semibold truncate mb-1",
                    title=file["original_filename"],
                ),
                rx.el.p(
                    f"{file['size']} • {file['uploaded_by']}",
                    class_name="text-xs text-gray-500 mb-4",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex flex-col",
        ),
        rx.el.div(
            rx.el.a(
                rx.el.button(
                    rx.icon("download", class_name="h-4 w-4"),
                    "Télécharger",
                    class_name="flex items-center justify-center gap-2 w-full bg-slate-800 hover:bg-slate-700 text-gray-300 text-sm py-2 rounded-lg transition-colors border border-slate-700",
                ),
                href=rx.get_upload_url(file["filename"]),
                target="_blank",
                class_name="mb-2 block",
            ),
            rx.cond(
                AuthState.is_admin,
                rx.el.button(
                    rx.icon("trash-2", class_name="h-4 w-4"),
                    "Supprimer",
                    on_click=lambda: FileState.delete_file(
                        file["id"], file["filename"]
                    ),
                    class_name="flex items-center justify-center gap-2 w-full bg-red-900/20 hover:bg-red-900/40 text-red-500 text-sm py-2 rounded-lg transition-colors border border-red-900/30",
                ),
            ),
            class_name="mt-auto",
        ),
        class_name="bg-slate-900 border border-slate-800 rounded-xl p-5 hover:border-emerald-500/30 transition-all flex flex-col justify-between",
    )


def upload_zone() -> rx.Component:
    return rx.el.div(
        rx.upload.root(
            rx.el.div(
                rx.icon("cloud-upload", class_name="h-12 w-12 text-emerald-500 mb-4"),
                rx.el.h3(
                    "Glissez vos fichiers ici",
                    class_name="text-lg font-semibold text-white mb-2",
                ),
                rx.el.p(
                    "Supporte PDF, PNG, JPG (Max 10MB)",
                    class_name="text-sm text-gray-500 mb-6",
                ),
                rx.el.button(
                    "Sélectionner des fichiers",
                    class_name="bg-slate-800 hover:bg-slate-700 text-white px-4 py-2 rounded-lg transition-colors border border-slate-700",
                ),
                class_name="flex flex-col items-center justify-center p-8 border-2 border-dashed border-slate-700 rounded-xl bg-slate-800/30 hover:bg-slate-800/50 transition-all cursor-pointer",
            ),
            id="upload_area",
            accept={
                "image/png": [".png"],
                "image/jpeg": [".jpg", ".jpeg"],
                "image/webp": [".webp"],
                "application/pdf": [".pdf"],
            },
            multiple=True,
            max_files=5,
            max_size=10 * 1024 * 1024,
            class_name="w-full",
        ),
        rx.el.div(
            rx.foreach(
                rx.selected_files("upload_area"),
                lambda file: rx.el.div(
                    rx.icon("file", class_name="h-4 w-4 text-emerald-500 mr-2"),
                    rx.el.span(file, class_name="text-sm text-gray-300 truncate"),
                    class_name="flex items-center p-2 bg-slate-800 rounded border border-slate-700",
                ),
            ),
            class_name="grid grid-cols-1 md:grid-cols-2 gap-2 mt-4",
        ),
        rx.el.div(
            rx.el.button(
                rx.icon("upload", class_name="h-4 w-4 mr-2"),
                "Envoyer les fichiers",
                on_click=FileState.handle_upload(
                    rx.upload_files(upload_id="upload_area")
                ),
                class_name="bg-emerald-600 hover:bg-emerald-700 text-white px-6 py-3 rounded-xl font-bold shadow-lg shadow-emerald-900/20 flex items-center",
            ),
            rx.el.button(
                "Effacer la sélection",
                on_click=rx.clear_selected_files("upload_area"),
                class_name="text-gray-500 hover:text-white text-sm px-4",
            ),
            class_name="flex items-center gap-4 mt-6",
        ),
        rx.cond(
            FileState.upload_status,
            rx.el.p(
                FileState.upload_status,
                class_name=f"mt-4 text-sm font-medium {FileState.upload_status_color}",
            ),
        ),
        class_name="mb-12",
    )


def files_page() -> rx.Component:
    return layout(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    "Gestion des Fichiers",
                    class_name="text-3xl font-bold text-white mb-4",
                ),
                rx.el.p(
                    "Espace de partage sécurisé. Tous les fichiers sont scannés et validés.",
                    class_name="text-gray-400 mb-8",
                ),
                rx.cond(
                    AuthState.is_authenticated,
                    upload_zone(),
                    rx.el.div(
                        rx.icon("lock", class_name="h-8 w-8 text-gray-500 mb-4"),
                        rx.el.p(
                            "Connectez-vous pour uploader des fichiers.",
                            class_name="text-gray-400",
                        ),
                        class_name="bg-slate-800/50 border border-slate-800 rounded-xl p-8 text-center mb-12",
                    ),
                ),
                rx.el.div(
                    rx.el.h2(
                        "Fichiers Disponibles",
                        class_name="text-xl font-bold text-white mb-6",
                    ),
                    rx.cond(
                        FileState.files.length() > 0,
                        rx.el.div(
                            rx.foreach(FileState.files, file_card),
                            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6",
                        ),
                        rx.el.div(
                            rx.el.p(
                                "Aucun fichier disponible.",
                                class_name="text-gray-500 italic",
                            )
                        ),
                    ),
                ),
                class_name="max-w-7xl mx-auto px-6 py-12",
            ),
            on_mount=FileState.load_files,
        )
    )