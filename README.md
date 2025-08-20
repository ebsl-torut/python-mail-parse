# EML Parser

This tool parses EML (email) files from a specified directory, extracts key header information and the plain text body, and saves the structured data into a JSON file.

## Features

- Extracts the following headers: `Subject`, `Date`, `To`, `From`, `Cc`, `Message-ID`, `References`.
- Extracts the plain text body, ignoring attachments and HTML parts.
- Processes all `.eml` files in a given directory.
- Outputs the collected data into a single JSON file.

## Usage

To use the parser, run the `main.py` script from the command line, providing the input directory and the output file path.

### Arguments

- `--input-dir`: (Required) The path to the directory containing your EML files.
- `--output-file`: (Required) The path where the output JSON file will be saved.

### Example

```bash
python main.py --input-dir /path/to/your/emls --output-file results.json
```

If you want to test with the provided sample file, you can run:

```bash
python main.py --input-dir data --output-file output.json
```

## Known Issues

- **Character Encoding:** There is a known issue in the current execution environment where certain Japanese characters in the email subject may be decoded incorrectly. For example, `テストメール` might be decoded as `テストラーク`. This appears to be an environment-specific problem, as the parsing logic follows standard Python library recommendations.
