# Email Masker

A tiny Python command-line utility that masks the local part of an email address while keeping the domain visible.

## What it does

- Prompts the user for an email address.
- Masks the characters before the `@` symbol.
- Preserves the first and last character of the local part when possible.
- Prints the masked email to the console.

## Example

Input:

```text
john.doe@example.com
```

Output:

```text
j******e@example.com
```

## Project structure

- `app.py` — main entry point for the command-line app.
- `utils.py` — contains the `mask_email()` helper function.

## How it works

The masking logic splits the email at `@`, checks the local part length, and replaces the middle characters with asterisks. If the local part is 2 characters or fewer, the email is returned unchanged.

## Requirements

- Python 3.x

## Run the app

```bash
python app.py
```

## Notes

This project is useful as a simple example of string handling, basic input/output, and code organization in Python.
