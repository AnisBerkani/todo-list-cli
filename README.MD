# todo-list-cli

A basic CLI todo-list application that supports CRUD operations. Users can create tasks, validate or unvalidate them, and organize them into collections.

## Collection System

The collection system is similar to the folder system found in operating systems: each collection groups tasks related to a specific topic.

The application allows users to:

- Perform CRUD operations on collections.
- Add and delete tasks within collections, subject to storage limits.
- Organize tasks into separate collections for better task management.

The collection system includes a default collection named `__default__`, which has unlimited storage capacity and cannot be deleted.