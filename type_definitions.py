"""
Type definitions for Code Executor
"""

from dataclasses import dataclass
from typing import TypedDict


@dataclass
class ExecutionResult:
    """Result of code execution."""

    # Raw outputs
    markdown: str  # Raw markdown from nbconvert (with image references)
    success: bool  # Whether execution succeeded
    images: list[str]  # List of image file paths on host
    csv_files: list[str]  # List of generated CSV/Excel files
    stdout: str | None = None  # Standard output (if available)
    stderr: str | None = None  # Standard error (if available)
    execution_time: float | None = None  # Execution time in seconds

    # Processed outputs (for AI and web display)
    markdown_processed: str | None = None  # Markdown with resolved image paths
    markdown_with_images: str | None = None  # Markdown with base64-embedded images
    image_map: dict[str, str] | None = None  # Mapping: markdown_ref -> actual_path


class ExecutionConfig(TypedDict, total=False):
    """Configuration for code execution."""

    container_name: str
    max_retries: int
    timeout: int | None  # Timeout in seconds
    cleanup: bool  # Whether to cleanup container after execution
    image_output_dir: str  # Directory for images in container
    host_temp_dir: str  # Temporary directory on host
