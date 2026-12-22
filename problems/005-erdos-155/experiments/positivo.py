"""Prueba positiva guiada por los extremos de la regla conocida de diámetro 623."""

from itertools import combinations
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("Ejecutar sin -O.")


def sustituir(texto, antes, despues):
    assert texto.count(antes) == 1, antes
    return texto.replace(antes, despues)


def guiar(nombre, extremos):
    texto = Path(__file__).with_name(nombre+".cpp").read_text()
    texto = sustituir(texto, "L <= 587", "L <= 623")
    texto = re.sub(r"\[(589|590|600)\]", "[640]", texto)
    if nombre == "barrido":
        texto = texto.replace("592", "640")
        cambios = [("void profile(int budget) {", "if(a[2]!=ta[2]||b[2]!=tb[2]||a[3]!=ta[3]||b[3]!=tb[3])return;"),
                   ("int q = Y.p;", "if(p!=ta[i]||q!=tb[i])continue;"),
                   ("b[i] = L - y;", "if(x!=ta[i]||L-y!=tb[i])continue;")]
    else:
        texto = sustituir(texto, "a.x[2] + b.x[2] <= 28", "a.x[2] + b.x[2] <= 39")
        cambios = [("void seed() {", "if(a.x[2]!=ta[2]||b.x[2]!=tb[2]||a.x[3]!=ta[3]||b.x[3]!=tb[3])return;"),
                   ("const auto& Y = options[1][k - 4][u];", "if(X.value!=ta[i]||Y.value!=tb[i])continue;"),
                   ("b.x[i] = y;", "if(x!=ta[i]||y!=tb[i])continue;")]
    for lugar, condicion in cambios:
        texto = sustituir(texto, lugar, lugar+"\n"+condicion)
    assert texto.count("throw runtime_error(") == 1
    texto = re.sub(r'throw runtime_error\("[^"]+"\);', "exit(42);", texto)
    return "#include <cstdlib>\n"+extremos+texto


def comprobar(nombre, directorio):
    linea = Path(__file__).with_name("reglas.txt").read_text().splitlines()[1]
    original = list(map(int, linea.split(":")[1].split()))
    regla = sorted(623-x for x in original)
    dif = {y-x for x, y in combinations(regla, 2)}
    assert len(regla) == 29 and len(dif) == 406 and max(dif) == 623 and 116 not in dif
    extremos = "".join("constexpr int "+v+"[]={"+",".join(map(str, t[:10]))+"};\n"
                       for v, t in (("ta", regla), ("tb", original)))
    fuente = directorio / (nombre+".cpp")
    fuente.write_text(guiar(nombre, extremos))
    binario = directorio / nombre
    subprocess.run(["c++", "-std=c++20", "-O1", "-fsanitize=undefined,address",
                    "-fno-sanitize-recover=all", fuente, "-o", binario], check=True, timeout=60)
    for d in (624, 116):
        r = subprocess.run([binario, "623", str(d), "3", "7", "0", "1"],
                           capture_output=True, text=True, timeout=20)
        assert r.returncode == 42, r.stderr
        assert sorted(map(int, r.stderr.replace("Testigo", "").split())) == regla
        print(nombre, d, "623")


if __name__ == "__main__":
    with TemporaryDirectory() as carpeta:
        for fuente in ("barrido", "contraste_barrido"):
            comprobar(fuente, Path(carpeta))
