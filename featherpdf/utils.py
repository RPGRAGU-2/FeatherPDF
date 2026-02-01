import os

def get_app_icon():
    """
    Returns the path to the app icon if it exists.
    Looks in the data/icons folder relative to the project root.
    """
    try:
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        icon_path = os.path.join(base_dir, "data", "icons", "icon.png")
        if os.path.exists(icon_path):
            return icon_path
    except Exception:
        pass
    return None

# Placeholder for future utils
def placeholder_function():
    return True
