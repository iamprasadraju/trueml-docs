# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = "TrueML"
copyright = "2026, Prasad Raju G (Creator of TrueML)"
author = "Prasad Raju G"
release = "0.1.0"
html_title = "TrueML"

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx.ext.mathjax",
]

templates_path = ["_templates"]
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = "breeze"
html_static_path = ["_static"]
html_css_files = ["assets/header-logo.css"]
pygments_light_style = "github-light"
pygments_dark_style = "github-dark"
html_theme_options = {
    "external_links": [
        {
            "name": "TrueML on GitHub",
            "url": "https://github.com/iamprasadraju/TrueML",
            "icon": "mark-github",
        }
    ],
    "footer": "footer-copyright-custom.html",
    "header_tabs": False,
    "light_logo": "assets/trueml-dark.svg",
    "dark_logo": "assets/trueml-light.svg",
}
