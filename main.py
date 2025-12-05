# main.py
import os
from nicegui import ui
from portfolio_page import create_home_page

create_home_page()

# Use PORT from the environment if it exists, otherwise 8081 for local dev
port = int(os.environ.get("PORT", 8081))

ui.run(
    reload=False,
    port=port,
    host="0.0.0.0",   # important so the outside world can see it
)
