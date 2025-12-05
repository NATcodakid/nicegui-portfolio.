# portfolio_page.py
# Base website layout for the NiceGUI portfolio.

from nicegui import ui
from portfolio_data import student_name, tagline, skills, projects

# === NEW IN COURSE 2 START ===
from random import choice
from portfolio_data import fun_facts, social_links
# === NEW IN COURSE 2 END ===


def create_home_page() -> None:
    """Create the full-page portfolio home layout."""

    # Outer wrapper: fills the whole screen
    with ui.element('div').classes(
        "w-screen min-h-screen bg-slate-950 text-slate-100 flex flex-col"
    ):

        # ---------- TOP NAV BAR ----------
        with ui.row().classes(
            "w-full justify-between items-center px-6 md:px-10 py-3 "
            "bg-slate-900/90 backdrop-blur sticky top-0 z-10"
        ):
            ui.label(f"{student_name}'s Portfolio").classes(
                "text-lg md:text-xl font-semibold"
            )

            with ui.row().classes("gap-4 items-center text-sm md:text-base"):
                home_button = ui.button("Home").props("flat color=primary")
                skills_button = ui.button("Skills").props("flat")
                projects_button = ui.button("Projects").props("flat")
                fun_facts_button = ui.button("Fun Facts").props("flat")

                # Social links (placeholders from portfolio_data)
                if "github" in social_links:
                    ui.link(
                        "",
                        target=social_links["github"],
                        new_tab=True,
                    ).classes("text-slate-300").props("icon=code")
                if "website" in social_links:
                    ui.link(
                        "",
                        target=social_links["website"],
                        new_tab=True,
                    ).classes("text-slate-300").props("icon=public")

        # ---------- HERO SECTION ----------
        # === NEW IN COURSE 3 START ===
        with ui.column().classes(
            "w-full items-center py-12 md:py-16 "
            "bg-gradient-to-r from-sky-500/20 via-indigo-500/15 to-emerald-500/20"
        ):
            with ui.row().classes(
                "w-full max-w-5xl px-6 md:px-4 gap-8 items-center "
                "flex-col md:flex-row"
            ):
                # Left side: text, CTA, stats
                with ui.column().classes(
                    "items-center md:items-start gap-3 flex-1"
                ):
                    ui.label(f"✨ Hi, I'm {student_name}").classes(
                        "text-3xl md:text-5xl font-bold tracking-tight"
                    )
                    ui.label(tagline).classes(
                        "text-base md:text-lg text-slate-200 max-w-xl"
                    )

                    with ui.row().classes("gap-3 mt-2 flex-wrap"):
                        ui.button(
                            "View my projects",
                            on_click=lambda e: show_page("projects"),
                        ).classes(
                            "bg-sky-500 hover:bg-sky-400 text-slate-950 text-sm "
                            "font-semibold px-4 py-2 rounded-full transition"
                        )
                        ui.button(
                            "View my skills",
                            on_click=lambda e: show_page("skills"),
                        ).props("flat").classes(
                            "border border-slate-400/60 text-slate-100 text-sm "
                            "px-4 py-2 rounded-full hover:bg-slate-800 transition"
                        )

                    with ui.row().classes(
                        "gap-4 mt-4 text-xs text-slate-200 flex-wrap"
                    ):
                        ui.label(f"Projects: {len(projects)}")
                        ui.label(f"Skills: {len(skills)}")
                        ui.label(f"Fun facts: {len(fun_facts)}")

                # Right side: "Now playing" card with subtle animation
                with ui.column().classes(
                    "flex-1 items-center md:items-end mt-6 md:mt-0"
                ):
                    with ui.card().classes(
                        "bg-slate-900/80 border border-sky-500/40 "
                        "rounded-2xl p-4 shadow-xl animate-pulse"
                    ):
                        ui.label("Now playing").classes(
                            "text-xs uppercase tracking-wide text-slate-400"
                        )
                        ui.label("My coding journey").classes(
                            "text-lg font-semibold"
                        )
                        ui.label(
                            "Building projects, learning Python, and exploring the web."
                        ).classes("text-xs text-slate-300 mt-1")
        # === NEW IN COURSE 3 END ===

        # ---------- MAIN CONTENT AREA ----------
        with ui.column().classes("w-full items-center py-8 md:py-12 flex-1"):

            # HOME PAGE: preview version
            with ui.column().classes(
                "w-full max-w-5xl px-6 md:px-4 gap-10"
            ) as home_page:

                # ABOUT
                with ui.card().classes(
                    "w-full bg-slate-900/90 rounded-2xl shadow-lg "
                    "hover:shadow-xl transition-transform hover:-translate-y-1"
                ):
                    ui.label("👋 About Me").classes("text-2xl font-semibold")
                    ui.label(
                        "Hi! I am learning Python and building small projects to practice what I know."
                    ).classes("mt-1 text-slate-200")
                    ui.label(
                        "You can replace this text with your own story."
                    ).classes("mt-3 text-xs text-slate-400")

                # SKILLS (preview)
                with ui.card().classes(
                    "w-full bg-slate-900/90 rounded-2xl shadow-lg "
                    "hover:shadow-xl transition-transform hover:-translate-y-1"
                ):
                    ui.label("🧠 My Skills (preview)").classes(
                        "text-2xl font-semibold"
                    )
                    ui.label(
                        "Here are some things I can do in Python."
                    ).classes("mt-1 text-slate-200")

                    with ui.column().classes("mt-3 gap-1"):
                        for skill in skills:
                            ui.label(f"• {skill}").classes("text-sm md:text-base")

                # PROJECTS (preview)
                with ui.card().classes(
                    "w-full bg-slate-900/90 rounded-2xl shadow-lg "
                    "hover:shadow-xl transition-transform hover:-translate-y-1 mb-8"
                ):
                    ui.label("🚀 My Projects (preview)").classes(
                        "text-2xl font-semibold"
                    )
                    ui.label(
                        "Here are some of the projects I have worked on."
                    ).classes("mt-1 text-slate-200")

                    with ui.row().classes("mt-3 gap-4 flex-wrap"):
                        for project in projects:
                            with ui.card().classes(
                                "bg-slate-800/90 w-full md:w-[280px] rounded-xl "
                                "shadow-md hover:shadow-xl transition-transform "
                                "hover:-translate-y-1"
                            ):
                                if "image_url" in project:
                                    ui.image(project["image_url"]).classes(
                                        "w-full h-32 object-cover rounded-md mb-2"
                                    )
                                ui.label(project["title"]).classes(
                                    "text-base md:text-lg font-semibold"
                                )
                                ui.label(project["short_description"]).classes(
                                    "text-xs text-slate-200 mt-1"
                                )

            # SKILLS PAGE (Course 3: interactive & less bland)
            with ui.column().classes(
                "w-full max-w-5xl px-6 md:px-4 gap-4"
            ) as skills_page:
                # === NEW IN COURSE 3 START ===
                ui.label("🧠 Skills Page").classes("text-2xl font-semibold")
                ui.label(
                    "These are the Python skills I am practicing right now."
                ).classes("text-slate-200")

                # Highlight banner
                skill_highlight_label = ui.label(
                    "Click a skill card to highlight it here."
                ).classes(
                    "mt-2 text-xs md:text-sm text-slate-200 "
                    "bg-slate-900/80 border border-slate-700/60 "
                    "rounded-xl px-3 py-2"
                )

                with ui.row().classes(
                    "mt-4 gap-4 flex-wrap items-stretch"
                ):
                    def set_highlight(name: str) -> None:
                        skill_highlight_label.text = f"Highlighted skill: {name}"

                    for skill in skills:
                        with ui.card().classes(
                            "w-full md:w-[calc(50%-0.75rem)] "
                            "bg-slate-900/90 p-4 rounded-xl shadow-md "
                            "hover:shadow-xl transition-transform hover:-translate-y-1 "
                            "flex flex-col gap-2"
                        ):
                            with ui.row().classes(
                                "items-center justify-between gap-2"
                            ):
                                ui.label("⭐").classes("text-xl")
                                ui.label(skill).classes(
                                    "text-sm md:text-base font-semibold"
                                )

                            ui.label(
                                "This is one of my growing skills."
                            ).classes("text-xs text-slate-300")

                            ui.button(
                                "Highlight",
                                on_click=lambda e, s=skill: set_highlight(s),
                            ).classes(
                                "mt-auto text-[11px] px-3 py-1 rounded-full "
                                "bg-sky-500/80 hover:bg-sky-400 text-slate-950"
                            )
                # === NEW IN COURSE 3 END ===

            # PROJECTS PAGE: nicer grid layout, no weird stacking
            with ui.column().classes(
                "w-full max-w-5xl px-6 md:px-4 gap-4"
            ) as projects_page:
                ui.label("🚀 Projects Page").classes("text-2xl font-semibold")
                ui.label(
                    "These are some projects I have built or want to build."
                ).classes("text-slate-200")

                featured_label = ui.label(
                    "Featured project: none yet."
                ).classes("text-xs text-slate-300 mt-1")

                # Responsive grid: cards wrap nicely instead of stacking awkwardly
                with ui.row().classes("mt-3 gap-4 flex-wrap"):
                    for project in projects:
                        with ui.card().classes(
                            "bg-slate-900/90 p-3 rounded-xl shadow-md "
                            "hover:shadow-2xl transition-transform hover:-translate-y-1 "
                            "w-full md:w-[calc(50%-0.75rem)] xl:w-[calc(33%-0.75rem)]"
                        ):
                            # Project image
                            if "image_url" in project:
                                ui.image(project["image_url"]).classes(
                                    "w-full h-40 object-cover rounded-md mb-3"
                                )

                            # Title row
                            with ui.row().classes("items-center justify-between"):
                                ui.label(project["title"]).classes(
                                    "text-base md:text-lg font-semibold"
                                )
                                ui.label("Project").classes(
                                    "text-[10px] uppercase tracking-wide "
                                    "text-slate-400"
                                )

                            ui.label(project["short_description"]).classes(
                                "text-xs text-slate-200 mt-1"
                            )

                            # Simple tech pill(s)
                            with ui.row().classes("mt-2 gap-1 flex-wrap"):
                                tech_text = project.get("tech", "")
                                tech_parts = [t.strip() for t in tech_text.split(",") if t.strip()]
                                if not tech_parts:
                                    tech_parts = ["Python"]
                                for tech in tech_parts:
                                    ui.label(tech).classes(
                                        "text-[10px] px-2 py-1 rounded-full "
                                        "bg-slate-800 text-slate-200"
                                    )

                            # Links and actions
                            with ui.row().classes(
                                "mt-3 gap-2 flex-wrap items-center"
                            ):
                                if project.get("github_url"):
                                    ui.link(
                                        "GitHub",
                                        target=project["github_url"],
                                        new_tab=True,
                                    ).classes(
                                        "text-xs text-sky-400 underline"
                                    )
                                if project.get("live_url"):
                                    ui.link(
                                        "Live demo",
                                        target=project["live_url"],
                                        new_tab=True,
                                    ).classes(
                                        "text-xs text-emerald-400 underline"
                                    )

                                ui.button(
                                    "More details",
                                    on_click=lambda e, p=project: open_project_details(
                                        p
                                    ),
                                ).classes("text-[11px]")

                                ui.button(
                                    "Set as featured",
                                    on_click=lambda e, p=project: set_featured_project(
                                        p
                                    ),
                                ).classes("text-[11px]")

            # FUN FACTS PAGE (Course 3: feature card + gallery)
            with ui.column().classes(
                "w-full max-w-5xl px-6 md:px-4 gap-4"
            ) as fun_facts_page:
                # === NEW IN COURSE 3 START ===
                ui.label("🎉 Fun Facts Page").classes("text-2xl font-semibold")
                ui.label(
                    "Little things about me as a coder."
                ).classes("text-slate-200")

                # Random fun fact feature card
                with ui.card().classes(
                    "w-full bg-slate-900/90 rounded-2xl shadow-lg "
                    "border border-sky-500/40 p-4"
                ):
                    ui.label("Random fun fact").classes(
                        "text-xs uppercase tracking-wide text-slate-400"
                    )

                    random_fact_label = ui.label(
                        "Click the button to see a random fun fact."
                    ).classes("mt-2 text-sm text-slate-100")

                    def show_new_fun_fact(e) -> None:
                        random_fact_label.text = choice(fun_facts)

                    ui.button(
                        "Surprise me",
                        on_click=show_new_fun_fact,
                    ).classes(
                        "mt-3 text-xs px-3 py-1 rounded-full bg-sky-500/90 "
                        "hover:bg-sky-400 text-slate-950"
                    )

                # Fun fact gallery grid
                ui.label("Fun fact gallery").classes(
                    "mt-4 text-xs text-slate-300"
                )

                emojis = ["💡", "🎮", "🎨", "🚀", "🤖", "🎧", "📚", "🧪"]

                with ui.row().classes("mt-2 gap-4 flex-wrap"):
                    for index, fact in enumerate(fun_facts):
                        icon = emojis[index % len(emojis)]
                        with ui.card().classes(
                            "w-full md:w-[calc(50%-0.75rem)] "
                            "bg-slate-900/90 rounded-xl shadow-md p-3 "
                            "hover:shadow-xl hover:-translate-y-1 transition-transform"
                        ):
                            with ui.row().classes("items-center gap-2"):
                                ui.label(icon).classes("text-xl")
                                ui.label("Fun fact").classes(
                                    "text-[11px] uppercase tracking-wide "
                                    "text-slate-400"
                                )
                            ui.label(fact).classes(
                                "mt-1 text-xs text-slate-100"
                            )
                # === NEW IN COURSE 3 END ===

            # Only the home page is visible at the start
            skills_page.visible = False
            projects_page.visible = False
            fun_facts_page.visible = False

    # === NEW IN COURSE 3 START ===
    # Floating quick-nav pill in the bottom-right corner
    with ui.row().classes(
        "fixed bottom-4 right-4 bg-slate-900/90 border border-slate-700/80 "
        "rounded-full px-3 py-2 gap-2 shadow-xl text-xs items-center z-20"
    ):
        ui.label("Quick nav:").classes("text-slate-300")
        ui.button(
            "Home",
            on_click=lambda e: show_page("home"),
        ).props("flat").classes("text-slate-100")
        ui.button(
            "Projects",
            on_click=lambda e: show_page("projects"),
        ).props("flat").classes("text-slate-100")
    # === NEW IN COURSE 3 END ===

    # === NEW IN COURSE 2 START ===
    # Project detail dialog (shows larger image and links)
    project_dialog = ui.dialog()
    with project_dialog:
        with ui.card().classes("bg-slate-900 text-slate-100 max-w-lg"):
            detail_image = ui.image("").classes(
                "w-full h-48 object-cover rounded-md mb-3"
            )
            detail_title = ui.label("Project title").classes(
                "text-xl font-semibold"
            )
            detail_desc = ui.label("Project description").classes(
                "mt-2 text-sm"
            )
            detail_tech = ui.label("Tech used").classes(
                "mt-1 text-xs text-slate-400"
            )

            with ui.row().classes("mt-3 gap-3"):
                github_detail_link = ui.link(
                    "GitHub",
                    target="#",
                    new_tab=True,
                ).classes("text-xs text-sky-400 underline")
                live_detail_link = ui.link(
                    "Live demo",
                    target="#",
                    new_tab=True,
                ).classes("text-xs text-emerald-400 underline")

            ui.button("Close", on_click=project_dialog.close).classes("mt-3")

    # Helper function: open project detail dialog
    def open_project_details(project_data) -> None:
        detail_title.text = project_data["title"]
        detail_desc.text = project_data["short_description"]
        detail_tech.text = f"Tech used: {project_data['tech']}"
        if project_data.get("image_url"):
            detail_image.source = project_data["image_url"]
        else:
            detail_image.source = ""
        if project_data.get("github_url"):
            github_detail_link.target = project_data["github_url"]
        else:
            github_detail_link.target = "#"
        if project_data.get("live_url"):
            live_detail_link.target = project_data["live_url"]
        else:
            live_detail_link.target = "#"
        project_dialog.open()

    # Helper function: set featured project label
    def set_featured_project(project_data) -> None:
        featured_label.text = f"Featured project: {project_data['title']}"

    # Page switching: show one "page" at a time
    def show_page(name: str) -> None:
        home_page.visible = (name == "home")
        skills_page.visible = (name == "skills")
        projects_page.visible = (name == "projects")
        fun_facts_page.visible = (name == "fun_facts")

    home_button.on("click", lambda e: show_page("home"))
    skills_button.on("click", lambda e: show_page("skills"))
    projects_button.on("click", lambda e: show_page("projects"))
    fun_facts_button.on("click", lambda e: show_page("fun_facts"))
    # === NEW IN COURSE 2 END ===
