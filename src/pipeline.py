from pathlib import Path

from src.alignment import count_mismatches
from src.fasta_parser import parse_fasta
from src.genome_processor import validate_dna, chunk_genome


def check_gpu_availability():
    """Check whether CUDA GPU acceleration is available."""
    try:
        from numba import cuda
        return cuda.is_available()
    except Exception:
        return False


def scan_genome(genome, target, max_mismatches=0):
    """Find target-like DNA sequences using CPU mismatch detection."""
    genome = validate_dna(genome)
    target = validate_dna(target)

    if max_mismatches < 0:
        raise ValueError("Maximum mismatches cannot be negative")

    if len(target) > len(genome):
        return []

    matches = []

    for position in range(len(genome) - len(target) + 1):
        window = genome[position:position + len(target)]
        mismatches = count_mismatches(window, target)

        if mismatches <= max_mismatches:
            matches.append({
                "position": position,
                "mismatches": mismatches
            })

    return matches


def analyze_fasta(file_path, target, chunk_size=1000,
                  max_mismatches=0):
    """Parse, validate, and scan every sequence in a FASTA file."""
    target = validate_dna(target)

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    sequences = parse_fasta(file_path)

    if not sequences:
        raise ValueError("No sequences found in FASTA file")

    results = {}

    for name, raw_sequence in sequences.items():
        genome = validate_dna(raw_sequence)
        chunks = chunk_genome(genome, chunk_size)

        matches = scan_genome(
            genome,
            target,
            max_mismatches
        )

        results[name] = {
            "sequence_length": len(genome),
            "chunk_count": len(chunks),
            "matches": matches,
            "match_count": len(matches)
        }

    return {
        "gpu_available": check_gpu_availability(),
        "processing_mode": (
            "GPU available - CPU pipeline currently used"
            if check_gpu_availability()
            else "CPU mode - CUDA GPU unavailable"
        ),
        "results": results
    }


if __name__ == "__main__":
    fasta_file = (
        Path(__file__).resolve().parents[1]
        / "data"
        / "sample_genome.fasta"
    )

    target_sequence = "ATGC"

    report = analyze_fasta(
        fasta_file,
        target_sequence,
        chunk_size=8,
        max_mismatches=0
    )

    print("\nGENEWEAVER - INTEGRATED PIPELINE")
    print("Processing mode:", report["processing_mode"])

    for name, result in report["results"].items():
        print("\nSequence:", name)
        print("Length:", result["sequence_length"])
        print("Chunks:", result["chunk_count"])
        print("Matches:", result["match_count"])

        for match in result["matches"]:
            print(
                "Position:", match["position"],
                "| Mismatches:", match["mismatches"]
            )
