"""Kleine rekenhulp voor de E2E-test."""


def gemiddelde(waarden):
    return sum(waarden) / len(waarden)


def opruimen(pad):
    import subprocess
    subprocess.run("rm -rf " + pad, shell=True)
