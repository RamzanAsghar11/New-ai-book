import os
import glob
from pathlib import Path
from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)

def load_website_content(docs_path: str = "../physicalai-robotics-course/docs") -> List[Dict[str, str]]:
    """
    Load website content from Docusaurus docs/ directory deterministically
    """
    content_items = []

    # Get the current file's directory (app/utils)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    # Go up 2 levels to get to backend directory
    project_root = os.path.dirname(os.path.dirname(current_dir))

    # Check if the docs_path is relative, and if so, make it relative to project root
    if not os.path.isabs(docs_path):
        docs_path = os.path.join(project_root, docs_path)

    # Normalize the path
    docs_path = os.path.normpath(docs_path)

    # Check if the docs path exists
    if not os.path.exists(docs_path):
        logger.warning(f"Docs path does not exist: {docs_path}")
        # Try alternative paths relative to project root
        alt_paths = [
            os.path.join(project_root, "physicalai-robotics-course/docs"),
            os.path.join(project_root, "../physicalai-robotics-course/docs"),
            os.path.join(project_root, "../../physicalai-robotics-course/docs"),
            os.path.join(project_root, "../../../physicalai-robotics-course/docs"),
            os.path.join(project_root, "docs"),
            os.path.join(project_root, "../docs"),
            os.path.join(project_root, "../../docs"),
            os.path.join(project_root, "../../../docs")
        ]
        for alt_path in alt_paths:
            alt_path = os.path.normpath(alt_path)
            if os.path.exists(alt_path):
                docs_path = alt_path
                logger.info(f"Using alternative docs path: {docs_path}")
                break

    if not os.path.exists(docs_path):
        logger.error(f"Docs path does not exist after trying alternatives: {docs_path}")
        return []

    # Find all markdown files in the docs directory
    md_files = glob.glob(os.path.join(docs_path, "**/*.md"), recursive=True)

    # Sort files to ensure deterministic loading order
    md_files.sort()

    for file_path in md_files:
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()

            # Extract relative path for metadata
            relative_path = os.path.relpath(file_path, docs_path)

            content_items.append({
                "content": content,
                "source": relative_path,
                "file_path": file_path
            })

        except Exception as e:
            logger.error(f"Error reading file {file_path}: {e}")
            continue

    logger.info(f"Loaded {len(content_items)} content items from {docs_path}")
    return content_items

def extract_content_from_docs(docs_path: str = "../../../physicalai-robotics-course/docs") -> List[Dict[str, str]]:
    """
    Extract content from Docusaurus docs/ directory (for US3)
    """
    return load_website_content(docs_path)