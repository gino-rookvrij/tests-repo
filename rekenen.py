"""Kleine rekenhulp voor de E2E-test."""
import shutil


def gemiddelde(waarden):
    if not waarden:
        return None
    return sum(waarden) / len(waarden)


def opruimen(pad):
    shutil.rmtree(pad)
