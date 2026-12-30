Changelog
#########

v.2.2.0
=======

* **Locals** and **Globals** variable trees are combined into a single tabbed box.
* Fixed a security issue: web pages from other origins could connect to the debugger console
  and run code in the debugged process.

v.2.1.0
=======

* **Globals** and **Locals** boxes show variables as expandable trees with object attributes,
  properties and collection items.

v.2.0.1
=======

* Minor fixes.

v.2.0.0
=======

* Fully reworked web-UI: light and dark modes, drop outdated dependencies.
* Internal changes: a new async web-server, removed external runtime dependencies,
  unified code with ``kodi.web-pdb`` project.

v.1.6.3
=======
* Fixed incompatibility with latest Bottle versions

v.1.6.2
=======
* Rewrite tests with the latest Selenium version.
* Bump asyncore-wsgi version in dependencies.

v.1.6.0
=======

* Removed Python 2 support.
* Moved to the modern Python package layout.

v.1.5.7
=======

* Updated frontend dependencies.

v.1.5.6
=======

* Fixed the issue when a local variable could not be assigned from the debugger console.
* Updated frontend dependencies.

v.1.5.3
=======

* Fixed the issue with a closed debugger still being stored in ``active_instance``
  class property that prevented starting a new debugger session (thanks to **maiamcc**).

v.1.5.2
=======

* Updated frontend dependencies.

v.1.5.1
=======

* Fixed using ``inspect`` command for variables with ``None`` values.

v.1.5.0
=======

* Added ``inspect`` command.

v.1.4.4
=======

* Upgrade Prism.js to v.1.15.0

v.1.4.3
=======

* Use gzip compression instead of deflate for web-console endpoints
  (`more info <https://stackoverflow.com/a/9856879/4819775>`_).

v.1.4.2
=======

* Bump ``asyncore-wsgi`` dependency version. This fixes issues with the web-UI
  on some platforms.
* Code cleanup.

v.1.4.1
=======

* Use full path for setting and removing breakpoints.

v.1.4.0
=======

* Replaced a wsgiref-based multi-threaded WSGI server with a single-threaded
  asynchronous WSGI/WebSocket server.
* Implemented WebSockets instead of periodic back-end polling for retrieving
  updated debugger data.

v.1.3.5
=======

* Fix crash when clearing a breakpoint on Linux.
* Fix autoscrolling on large files.
* Move frontend to modern JavaScript syntax and tooling.
* Optimize Python syntax highlighting performance.

v.1.3.4
=======

* Fix a bug with patched ``cl`` command not working.

v.1.3.3
=======

* Fixed setting ``set_trace()`` at the last line of a Python script.
* Fixed clearing a breakpoint at setups with the current workdir different
  from the current module directory.

v.1.3.2
=======

* Internal changes.

v.1.3.1
=======

* Now if web-console data haven't changed
  the back-end sends "null" response body instead of a 403 error.

v.1.3.0
=======

* Implemented a multi-threaded WSGI server to increase responsiveness of the web-UI.

v.1.2.2
=======

* Added deflate compression for data sent to a browser.
* Attempt to fix **Current file** box auto-scrolling.

v.1.2.1
=======

* Logger fix.

v.1.2.0
=======

* Minor UI redesign.
* Added a quick action toolbar and hotkeys for common commands.
* Added a quick help dialog.
* Breakpoints can be added/deleted with a click on a line number.
* The **Currrent file** box is not auto-scrolled if the current line hasn't changed.
* Multiple ``set_trace()`` and ``post_mortem()`` calls are processed correctly.
* Added random web-UI port selection with ``port=-1``.

v.1.1.0
=======

* Initial PyPI release
