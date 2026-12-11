import pytest

from src.pipeline import scan_genome, analyze_fasta


def test_exact_match():
    results = scan_genome("ATGCATGC", "ATGC")
    assert results == [
        {"position": 0, "mismatches": 0},
        {"position": 4, "mismatches": 0}
    ]


def test_match_with_one_mismatch():
    results = scan_genome(
        "ATGCATGT",
        "ATGC",
        max_mismatches=1
    )

    assert results[-1] == {
        "position": 4,
        "mismatches": 1
    }


def test_target_longer_than_genome():
    assert scan_genome("ATG", "ATGC") == []


def test_invalid_dna():
    with pytest.raises(ValueError):
        scan_genome("ATGX", "ATGC")


def test_analyze_fasta(tmp_path):
    fasta = tmp_path / "sample.fasta"
    fasta.write_text(
        ">gene1\nATGCATGC\n",
        encoding="utf-8"
    )

    report = analyze_fasta(
        fasta,
        "ATGC",
        chunk_size=4
    )

    result = report["results"]["gene1"]

    assert result["sequence_length"] == 8
    assert result["chunk_count"] == 2
    assert result["match_count"] == 2


def test_invalid_chunk_size(tmp_path):
    fasta = tmp_path / "sample.fasta"
    fasta.write_text(">gene1\nATGC\n", encoding="utf-8")

    with pytest.raises(ValueError):
        analyze_fasta(fasta, "ATGC", chunk_size=0)
