# REPO-IS-READY
A simple Python tool to check if your project is ready for GitHub.

The goal is to make preparing a GitHub repository simpler and more organized.

## How It Works

```mermaid
flowchart TD
    A[Enter project folder] --> B[Scan project folder]

    B --> C[Essential files]
    B --> D[Security check]
    B --> E[Large files]

    C --> F[Display scan results]
    D --> F
    E --> F

    style A fill:#DBEAFE,stroke:#7C9BC5,color:#243B53
    style B fill:#DBEAFE,stroke:#7C9BC5,color:#243B53
    style C fill:#FEF3C7,stroke:#C4A35A,color:#55421C
    style D fill:#FEF3C7,stroke:#C4A35A,color:#55421C
    style E fill:#FEF3C7,stroke:#C4A35A,color:#55421C
    style F fill:#DCFCE7,stroke:#6BA583,color:#244D35
```

## Features

- Checks for README.md, .gitignore, and LICENSE files.
- Detects a .env file in the main project folder.
- Identifies files larger than 10 MB.
- Excludes the .git directory from file scanning.
- Validates the project folder path.
- Displays scan results in the terminal.
- Requires no external libraries.

## Limitations

This version performs basic file checks.
It does not verify Git tracking status, inspect file
contents for secrets, or guarantee repository security.
