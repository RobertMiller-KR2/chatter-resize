Chatter Resize
==============

Version
-------

19.0.1.0.9

Overview
--------

Chatter Resize is an Odoo 19 backend module that makes the standard form chatter panel resizable.

The module targets backend form views that use the standard Odoo mail chatter container. It does not modify Website pages and does not require an external service.

Installation
------------

#. Copy the ``kr2_chatter_resize`` folder into the custom addons path.
#. Restart or rebuild Odoo.
#. Go to :menuselection:`Apps` and click :guilabel:`Update Apps List`.
#. Search for :guilabel:`Chatter Resize`.
#. Install or upgrade the module.
#. Hard refresh the browser.

Usage
-----

Open a backend form view with chatter. Move the mouse to the left edge of the chatter panel and drag the resize handle left or right.

Privacy
-------

This module does not collect, transmit, or store user data outside the Odoo database or browser local storage. Browser local storage is used only to remember the user's preferred chatter panel width.
