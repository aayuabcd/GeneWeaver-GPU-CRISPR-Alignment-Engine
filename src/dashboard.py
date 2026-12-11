
from pathlib import Path

from textual.app import App, ComposeResult
from textual.containers import Vertical, Horizontal
from textual.widgets import Header, Footer, Static, ProgressBar


class GeneWeaverDashboard(App):
    """Interactive GeneWeaver CRISPR Alignment Engine dashboard."""

    TITLE = "GeneWeaver - CRISPR Alignment Engine"

    CSS = """
    Screen {
        background: #101820;
        color: white;
    }

    #title {
        color: cyan;
        text-align: center;
        text-style: bold;
        padding: 1;
    }

    .panel {
        border: round cyan;
        padding: 1;
        margin: 1;
        height: auto;
    }

    ProgressBar {
        margin: 1;
    }

    #footer_text {
        text-align: center;
        padding: 1;
    }
    """

    BINDINGS = [
        ("q", "quit", "Quit"),
        ("r", "refresh_status", "Refresh"),
    ]

    def compose(self) -> ComposeResult:
        """Create dashboard layout."""

        yield Header()

        with Vertical():

            yield Static(
                "GENEWEAVER - CRISPR ALIGNMENT ENGINE",
                id="title"
            )

            with Horizontal():

                yield Static(
                    "CPU ALIGNMENT\n"
                    "Status: Available\n"
                    "Algorithm: Mismatch Detection",
                    classes="panel"
                )

                yield Static(
                    "GPU ACCELERATION\n"
                    "Status: Checking...",
                    id="gpu_status",
                    classes="panel"
                )

            with Vertical(classes="panel"):

                yield Static("GENOME INFORMATION")

                yield Static(
                    "Sample: data/sample_genome.fasta"
                )

                yield Static(
                    "Processing: Checking...",
                    id="processing_status"
                )

                yield Static(
                    "Pipeline: Checking...",
                    id="pipeline_status"
                )

            with Vertical(classes="panel"):

                yield Static("PROJECT DEVELOPMENT")

                yield ProgressBar(
                    total=20,
                    show_eta=False,
                    id="project_progress"
                )

                yield Static(
                    "Development milestone: Day 10 / 20",
                    id="milestone_status"
                )

            yield Static(
                "Press R to refresh status | Q to exit",
                id="footer_text"
            )

        yield Footer()

    def on_mount(self) -> None:
        """Initialize dashboard after mounting."""

        self.query_one(
            "#project_progress",
            ProgressBar
        ).update(progress=10)

        self.action_refresh_status()

    def action_refresh_status(self) -> None:
        """Refresh GPU, FASTA and pipeline status."""

        # Check GPU availability
        try:
            from numba import cuda

            gpu_available = cuda.is_available()

        except Exception:
            gpu_available = False

        if gpu_available:
            gpu_status = "Available - CUDA detected"
        else:
            gpu_status = "Unavailable - CPU mode"

        self.query_one(
            "#gpu_status",
            Static
        ).update(
            f"GPU ACCELERATION\nStatus: {gpu_status}"
        )

        # Locate project files independently of current directory
        project_root = Path(__file__).resolve().parents[1]

        fasta_path = (
            project_root / "data" / "sample_genome.fasta"
        )

        pipeline_path = (
            project_root / "src" / "pipeline.py"
        )

        # Check FASTA file
        if fasta_path.exists():
            processing_status = "Sample FASTA file found"
        else:
            processing_status = "Sample FASTA file not found"

        self.query_one(
            "#processing_status",
            Static
        ).update(
            f"Processing: {processing_status}"
        )

        # Check pipeline file
        if pipeline_path.exists():
            pipeline_status = "Integrated pipeline available"
        else:
            pipeline_status = "Pipeline file not found"

        self.query_one(
            "#pipeline_status",
            Static
        ).update(
            f"Pipeline: {pipeline_status}"
        )


if __name__ == "__main__":
    GeneWeaverDashboard().run()
