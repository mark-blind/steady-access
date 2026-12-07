"""Apps page: installed programs, open windows, and the browser."""

from __future__ import annotations

from PyQt6.QtWidgets import (
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
)

from nexus_hybrid.ui.widgets import action_button, hint, page, section, tile

QUICK_LINKS = (
    ("Wikipedia", "The free encyclopedia", "https://en.wikipedia.org"),
    ("BBC News", "News from the BBC", "https://www.bbc.co.uk/news"),
    ("YouTube", "Video and music", "https://www.youtube.com"),
    ("Gmail", "Your email", "https://mail.google.com"),
    ("GOV.UK", "Government services", "https://www.gov.uk"),
    ("Weather", "Forecast for your area", "https://www.bbc.co.uk/weather"),
)


def build_apps_page(win):
    scroll, layout = page(
        "Apps & windows",
        "Programs on this computer, windows already open, and your browser - in big lists you can hear.",
    )
    section(layout, "Installed apps")
    row = QHBoxLayout()
    win.apps_search = QLineEdit()
    win.apps_search.setPlaceholderText("Filter apps by name...")
    win.apps_search.textChanged.connect(win._filter_apps)
    row.addWidget(win.apps_search, 1)
    row.addWidget(action_button("Rescan", win.refresh_apps))
    layout.addLayout(row)

    win.apps_list = QListWidget()
    win.apps_list.setMinimumHeight(260)
    win.apps_list.itemDoubleClicked.connect(lambda _: win.open_selected_app())
    layout.addWidget(win.apps_list, 1)

    app_row = QHBoxLayout()
    app_row.addWidget(action_button("Open selected app", win.open_selected_app, True))
    app_row.addWidget(action_button("Read this list aloud", win.read_apps))
    layout.addLayout(app_row)
    win.apps_status = QLabel("")
    win.apps_status.setObjectName("Muted")
    layout.addWidget(win.apps_status)

    section(layout, "Open windows")
    row2 = QHBoxLayout()
    row2.addWidget(action_button("Refresh windows", win.refresh_windows))
    row2.addWidget(action_button("Switch to selected window", win.activate_selected_window, True))
    row2.addStretch(1)
    layout.addLayout(row2)
    win.window_list = QListWidget()
    win.window_list.setMaximumHeight(190)
    layout.addWidget(win.window_list)
    win.windows_status = QLabel("")
    win.windows_status.setObjectName("Muted")
    win.windows_status.setWordWrap(True)
    layout.addWidget(win.windows_status)

    section(layout, "Go somewhere on the web")
    address_row = QHBoxLayout()
    win.address_edit = QLineEdit()
    win.address_edit.setPlaceholderText("Type an address, e.g. bbc.co.uk")
    win.address_edit.setAccessibleName("Web address")
    win.address_edit.returnPressed.connect(win.open_address)
    address_row.addWidget(win.address_edit, 1)
    address_row.addWidget(action_button("Open address", win.open_address, True))
    layout.addLayout(address_row)

    search_row = QHBoxLayout()
    win.search_edit = QLineEdit()
    win.search_edit.setPlaceholderText("Or search the web, e.g. bus timetable")
    win.search_edit.setAccessibleName("Web search")
    win.search_edit.returnPressed.connect(win.search_web)
    search_row.addWidget(win.search_edit, 1)
    search_row.addWidget(action_button("Search the web", win.search_web))
    layout.addLayout(search_row)

    win.web_status = QLabel("")
    win.web_status.setObjectName("Muted")
    win.web_status.setWordWrap(True)
    layout.addWidget(win.web_status)
    hint(layout, "Press Enter to go. Words with spaces are searched; anything else is treated as an address.")

    section(layout, "Quick links")
    grid = QGridLayout()
    grid.setSpacing(12)
    for index, (name, description, url) in enumerate(QUICK_LINKS):
        grid.addWidget(tile(name, description, lambda target=url: win._open_url(target)), index // 3, index % 3)
    layout.addLayout(grid)

    section(layout, "My saved sites")
    fav_row = QHBoxLayout()
    win.fav_name = QLineEdit()
    win.fav_name.setPlaceholderText("Name (optional)")
    win.fav_url = QLineEdit()
    win.fav_url.setPlaceholderText("Address, e.g. example.com")
    win.fav_url.returnPressed.connect(win.add_favourite)
    fav_row.addWidget(win.fav_name, 1)
    fav_row.addWidget(win.fav_url, 1)
    fav_row.addWidget(action_button("Save this site", win.add_favourite))
    layout.addLayout(fav_row)

    win.favourites_list = QListWidget()
    win.favourites_list.setMaximumHeight(180)
    win.favourites_list.itemDoubleClicked.connect(lambda _: win.open_favourite())
    layout.addWidget(win.favourites_list)

    fav_actions = QHBoxLayout()
    fav_actions.addWidget(action_button("Open saved site", win.open_favourite, True))
    fav_actions.addWidget(action_button("Remove saved site", win.remove_favourite))
    layout.addLayout(fav_actions)
    hint(layout, "Saved sites stay on this computer. Double-click a site to open it.")

    layout.addStretch(1)
    return scroll
