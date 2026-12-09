# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
import os
import sys
sys.path.insert(0, os.path.abspath('..'))


# -- Project information -----------------------------------------------------

project = 'ibmvia-autoconf'
copyright = '2024, Lachlan Gleeson, IBM'
author = 'Lachlan Gleeson'


# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
        'sphinx.ext.autodoc',
        'sphinx.ext.napoleon',
        'sphinx.ext.intersphinx',
        'sphinx_toolbox.collapse',
        'sphinx.ext.autosectionlabel'
]


# Add any paths that contain templates here, relative to this directory.
templates_path = ['_templates']

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']

# rst_prolog is prepended to every .rst file, making these substitutions available globally
rst_prolog = """
.. |br| raw:: html

   <br />
"""

#intersphinx_timeout = 3  # 3 seconds timeout
#intersphinx_mapping = {'pyivia', ("https://pyivia.readthedocs.io/en/latest/", None)}

# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = 'sphinx_rtd_theme'

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".

# Add custom JavaScript and CSS files for schema documentation
html_js_files = [
    'https://code.jquery.com/jquery-3.4.1.min.js',
    'https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/js/bootstrap.min.js',
    'https://use.fontawesome.com/facf9fa52c.js',
    'schema_doc.min.js',
    'schema_expand_collapse.js',
]

html_css_files = [
    'https://stackpath.bootstrapcdn.com/bootstrap/4.3.1/css/bootstrap.min.css',
    'https://fonts.googleapis.com/css?family=Overpass:300,400,600,800',
    'schema_doc.css',
    'schema_overrides.css',
    'table_nowrap.css'
]

html_static_path = ['_static', 'schema_html']

## Vanity url for schemas...

def _copy_schemas(app, exception):
    if exception is None and app.builder.format == 'html':
        import shutil
        shutil.copytree(
            os.path.join(app.srcdir, 'schemas'),
            os.path.join(app.outdir, 'schemas'),
            dirs_exist_ok=True,
        )

def setup(app):
    app.connect('build-finished', _copy_schemas)