Purpose
-------
- Given the URL of an RSS feed, download the complete RSS feed as XML.
- Display the contents of the RSS feed in a graphical user interface written in Python.
- For each item in the RSS feed, display a description, date, and other other metadata, and hyperlinks to download the content.
- If user selects (clicks on) a link to download the content for an item in the RSS feed, then download it and save using a descriptive name.
- Use separate thread(s) for downloading content and avoid too many simultaneous threads.

Language
--------
Use Python 3.11.

Tests
-----
- Every function and method must have a unit test, written using pytest. Omit tests of trivial functions and standard "magic" methods such as `__str__`.
- Tests should be a directory named "tests".
- Create a Github Action to run unit tests.
- Create a separate Github Action to run flake8 and black.


Style and Conventions
---------------------

- Use Python standard coding style.
- Include docstring comments for modules, classes, and functions using Sphinx style, but omit data type of parameters and returns in docstring comments.
- Use type hints for data types of parameters and return values.
- Use object-oriented code style, but top level functions are permitted where they make sense such as the main driver.
- Include a requirements.txt file for dependencies.
- Prefer Tkinter for graphical user interface (GUI).
- Separate the GUI code from other code, so that program can be used from a CLI without the GUI.
- Verify style using black and flake8

Documentation
-------------
- Document your actions in `README.md`.

