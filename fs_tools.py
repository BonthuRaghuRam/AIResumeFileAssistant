
"""
fs_tools.py

Core file system tools for AI Resume File Assistant.

Functions:
1. read_file()       - Read PDF, TXT and DOCX files.
2. list_files()      - List files with metadata.
3. write_file()      - Create and write files.
4. search_in_file()  - Search keywords inside files.
"""

from pathlib import Path
from datetime import datetime
from pypdf import PdfReader
from docx import Document


# --------------------------------------------------
# 1. READ FILE
# --------------------------------------------------

def read_file(filepath: str) -> dict:
    """
    Read PDF, TXT or DOCX file and extract its text.

    Args:
        filepath: Path of the file.

    Returns:
        Dictionary containing extracted content and metadata.
    """

    try:
        file_path = Path(filepath)

        # Check whether file exists
        if not file_path.exists():
            return {
                "success": False,
                "error": f"File not found: {filepath}"
            }

        # Check whether the path is a file
        if not file_path.is_file():
            return {
                "success": False,
                "error": "Provided path is not a file."
            }

        extension = file_path.suffix.lower()
        content = ""

        # Read PDF file
        if extension == ".pdf":
            pdf_reader = PdfReader(str(file_path))

            content = "\n".join(
                page.extract_text() or ""
                for page in pdf_reader.pages
            )

        # Read TXT file
        elif extension == ".txt":
            content = file_path.read_text(
                encoding="utf-8",
                errors="replace"
            )

        # Read DOCX file
        elif extension == ".docx":
            document = Document(str(file_path))

            paragraphs = [
                paragraph.text
                for paragraph in document.paragraphs
            ]

            # Also extract text from tables
            for table in document.tables:
                for row in table.rows:
                    paragraphs.append(
                        " | ".join(cell.text for cell in row.cells)
                    )

            content = "\n".join(paragraphs)

        else:
            return {
                "success": False,
                "error": f"Unsupported file format: {extension}"
            }

        # Extract file metadata
        metadata = {
            "filename": file_path.name,
            "extension": extension,
            "size_bytes": file_path.stat().st_size,
            "modified_date": datetime.fromtimestamp(
                file_path.stat().st_mtime
            ).isoformat(timespec="seconds")
        }

        return {
            "success": True,
            "filepath": str(file_path.resolve()),
            "content": content,
            "metadata": metadata
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


# --------------------------------------------------
# 2. LIST FILES
# --------------------------------------------------

def list_files(directory: str, extension: str = None) -> list:
    """
    List files in a directory with metadata.

    Args:
        directory: Directory path.
        extension: Optional extension filter (e.g. .pdf).

    Returns:
        List of dictionaries containing file information.
    """

    try:
        directory_path = Path(directory)

        if not directory_path.exists():
            return [{
                "success": False,
                "error": f"Directory not found: {directory}"
            }]

        if not directory_path.is_dir():
            return [{
                "success": False,
                "error": "Provided path is not a directory."
            }]

        # Normalize extension
        if extension:
            extension = extension.lower()

            if not extension.startswith("."):
                extension = "." + extension

        files = []

        for file_path in directory_path.iterdir():

            # Ignore directories
            if not file_path.is_file():
                continue

            # Apply extension filter
            if extension and file_path.suffix.lower() != extension:
                continue

            try:
                stat = file_path.stat()

                file_info = {
                    "name": file_path.name,
                    "filepath": str(file_path.resolve()),
                    "extension": file_path.suffix.lower(),
                    "size_bytes": stat.st_size,
                    "modified_date": datetime.fromtimestamp(
                        stat.st_mtime
                    ).isoformat(timespec="seconds")
                }

                files.append(file_info)

            except OSError:
                continue

        return sorted(files, key=lambda item: item["name"].lower())

    except Exception as e:
        return [{
            "success": False,
            "error": str(e)
        }]


# --------------------------------------------------
# 3. WRITE FILE
# --------------------------------------------------

def write_file(filepath: str, content: str) -> dict:
    """
    Write content into a file.
    Automatically creates parent directories.

    Args:
        filepath: Destination file path.
        content: Content to write.

    Returns:
        Dictionary containing operation status.
    """

    try:
        file_path = Path(filepath)

        # Create parent directories if they do not exist
        file_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        # Write content into the file
        file_path.write_text(
            content,
            encoding="utf-8"
        )

        return {
            "success": True,
            "message": "File created successfully.",
            "filepath": str(file_path.resolve()),
            "size_bytes": file_path.stat().st_size
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }


# --------------------------------------------------
# 4. SEARCH IN FILE
# --------------------------------------------------

def search_in_file(filepath: str, keyword: str) -> dict:
    """
    Search for a keyword inside a file.
    Search is case-insensitive.

    Returns matching text with surrounding context.

    Args:
        filepath: Path of the file.
        keyword: Keyword to search.

    Returns:
        Dictionary containing matches and context.
    """

    try:
        if not keyword or not keyword.strip():
            return {
                "success": False,
                "error": "Keyword cannot be empty."
            }

        # Read file using the existing read_file function
        result = read_file(filepath)

        if not result["success"]:
            return result

        content = result["content"]

        # Convert content and keyword to lowercase
        # to perform case-insensitive search
        lower_content = content.lower()
        lower_keyword = keyword.lower()

        matches = []
        start_position = 0
        context_size = 60

        # Find all occurrences
        while True:

            position = lower_content.find(
                lower_keyword,
                start_position
            )

            if position == -1:
                break

            # Extract surrounding context
            start = max(0, position - context_size)
            end = min(
                len(content),
                position + len(keyword) + context_size
            )

            context = content[start:end]

            matches.append({
                "keyword": keyword,
                "position": position,
                "context": context
            })

            # Move forward to find the next occurrence
            start_position = position + len(keyword)

        return {
            "success": True,
            "filepath": result["filepath"],
            "keyword": keyword,
            "total_matches": len(matches),
            "matches": matches
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e)
        }
